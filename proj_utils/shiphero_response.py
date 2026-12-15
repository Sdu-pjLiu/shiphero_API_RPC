"""解析转发结果并保留完整响应；业务异常处置由调用方完成。"""
import json
import math
from functools import lru_cache

import httpx
from graphql import OperationDefinitionNode, parse

from proj_utils.shiphero_context import ForwardContext


ERROR_CODES = {
    3: (400, "INVALID_ARGUMENT"), 5: (404, "NOT_FOUND"),
    6: (409, "ALREADY_EXISTS"), 7: (403, "PERMISSION_DENIED"),
    9: (412, "FAILED_PRECONDITION"), 10: (409, "ABORTED"),
    14: (503, "UNAVAILABLE"), 20: (400, "FORMAT_ERROR"),
    21: (503, "DEPENDENCY_TIMEOUT"), 22: (502, "UNEXPECTED_UPSTREAM_ERROR"),
    30: (429, "CREDIT_LIMIT"),
}

# 仅复制已选择的主集合总数，绝不把嵌套明细数量或本页长度当作总数。
COUNT_PATHS = {
    name: (name, "data", "total_count")
    for name in (
        "carrier_boxes", "custom_boxes", "inbound_shipments",
        "orders", "shipments", "shipping_containers",
    )
}


def response_count(data, operation, *, analyze=False):
    """主集合没有明确总数时缺省，合法的零保持为零。"""
    if analyze or operation not in COUNT_PATHS:
        return None
    value = data
    for key in COUNT_PATHS[operation]:
        if not isinstance(value, dict) or key not in value:
            return None
        value = value[key]
    return value if type(value) is int and 0 <= value < 2 ** 63 else None


@lru_cache(maxsize=256)
def document_operation(document):
    """只解析静态文档元信息，绝不生成或修改发送的 GraphQL。"""
    operation, = [n for n in parse(document).definitions if isinstance(n, OperationDefinitionNode)]
    root, = operation.selection_set.selections
    return (root.alias or root.name).value, operation.operation.value == "mutation"


def _text(value):
    if not isinstance(value, str):
        return False
    try:
        value.encode("utf-8")
    except UnicodeError:
        return False
    return True


def json_value_is_safe(value):
    """动态 Value 不接受会丢失整数精度、非有限数或非 JSON 类型的值。"""
    if isinstance(value, str):
        return _text(value)
    if value is None or isinstance(value, bool):
        return True
    if isinstance(value, int):
        return abs(value) <= 2 ** 53
    if isinstance(value, float):
        return math.isfinite(value)
    if isinstance(value, list):
        return all(json_value_is_safe(item) for item in value)
    if isinstance(value, dict):
        return all(_text(key) and json_value_is_safe(item) for key, item in value.items())
    return False


def _integer(value):
    return type(value) is int and -(2 ** 63) <= value < 2 ** 63


def _pick(source, strings=(), integers=(), booleans=()):
    result = {key: source[key] for key in strings if _text(source.get(key))}
    result.update({key: source[key] for key in integers if _integer(source.get(key))})
    result.update({key: source[key] for key in booleans if type(source.get(key)) is bool})
    return result


def _diagnostic(meta, value):
    if json_value_is_safe(value):
        return value
    meta["diagnostics_truncated"] = True
    meta["warnings"].append({"kind": "METADATA_UNPARSED", "message": "结构化扩展无法无损表示；完整值保留在 raw_response.body"})
    return None


def _segments(path):
    """保留字段名与下标类型，不能根据 field 名猜测错误路径。"""
    if not isinstance(path, list):
        return None
    if any(not _text(part) and not (_integer(part) and part >= 0) for part in path):
        return None
    return [{"field": part} if isinstance(part, str) else {"index": part} for part in path]


def _error(value, meta):
    if not isinstance(value, dict):
        return {"source": "UPSTREAM_GRAPHQL", "kind": "UPSTREAM_PROTOCOL_ERROR", "message": "上游错误项不是对象；原值见 raw_response.body"}
    result = _pick(value, ("message", "operation", "field", "request_id"))
    result["source"] = "UPSTREAM_GRAPHQL"
    extension = value.get("extensions")
    extension = extension if isinstance(extension, dict) else {}
    code = value.get("code", extension.get("code"))
    if _integer(code):
        result["upstream_code"] = code
        result["kind"] = ERROR_CODES.get(code, (502, "UNKNOWN_UPSTREAM_ERROR"))[1]
    else:
        result["kind"] = "UNCLASSIFIED_GRAPHQL_ERROR"
    if _text(extension.get("code")):
        result["symbolic_code"] = extension["code"]
    elif _text(code):
        result["symbolic_code"] = code
    details = value.get("details")
    if isinstance(details, list):
        result["details_total"] = len(details)
        result["details"] = [_pick(item, ("message",), ("code",)) for item in details if isinstance(item, dict)]
    path = _segments(value.get("path"))
    if path is not None:
        result["path"] = path
    if isinstance(value.get("locations"), list):
        result["locations"] = [{k: v for k, v in _pick(item, integers=("line", "column")).items() if 1 <= v <= 2147483647} for item in value["locations"] if isinstance(item, dict)]
    credits = _pick(value, ("time_remaining",), ("required_credits", "remaining_credits"))
    if credits:
        result["credits"] = credits
    # 同时保留整个错误对象的安全投影，已知字段中的非标准值也不被静默隐藏。
    result["additional_extensions"] = _diagnostic(meta, value)
    return result


def _extensions(value, meta):
    """只整理已知扩展，未知或格式不符的原值仍完整存在于原始实体。"""
    if value is None:
        return
    if not isinstance(value, dict):
        meta["warnings"].append({"kind": "METADATA_UNPARSED", "message": "extensions 不是对象；原值见 raw_response.body"})
        return
    scopes = value.get("scope_warnings")
    if isinstance(scopes, dict):
        for key, item in scopes.items():
            if isinstance(item, dict):
                warning = _pick(item, ("code", "message", "field_id", "parent_type", "field"), ("occurrences",))
                warning["kind"] = "SCOPE"
                if "field_id" not in warning and _text(key):
                    warning["field_id"] = key
                if isinstance(item.get("required_scopes"), list):
                    warning["required_scopes"] = [s for s in item["required_scopes"] if _text(s)]
                meta["warnings"].append(warning)
    throttling = value.get("throttling")
    if isinstance(throttling, dict):
        parsed = _pick(throttling, integers=("estimated_complexity", "cost"))
        quota = throttling.get("user_quota")
        if isinstance(quota, dict):
            parsed["user_quota"] = _pick(quota, ("expiration_date", "time_remaining"), ("credits_remaining", "max_available", "increment_rate"), ("is_expired",))
        if "cost_detail" in throttling:
            parsed["cost_detail"] = _diagnostic(meta, throttling["cost_detail"])
        meta["throttling"] = parsed
    # 保留整个扩展对象，避免已知节点内部的新字段被结构化投影遗漏。
    meta["additional_extensions"] = _diagnostic(meta, value)


def _null_paths(value, path=()):
    if value is None:
        segments = _segments(list(path))
        if segments is not None:
            yield {"segments": segments}
    elif isinstance(value, dict):
        for key, item in value.items():
            yield from _null_paths(item, (*path, key))
    elif isinstance(value, list):
        for index, item in enumerate(value):
            yield from _null_paths(item, (*path, index))


def _useful_data(value):
    """零、false 和空列表均为有效数据，根请求元信息不算业务数据。"""
    if value is None:
        return False
    if isinstance(value, dict):
        return any(_useful_data(item) for key, item in value.items() if key not in ("request_id", "complexity"))
    return True


def _strict_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def _reject_constant(value):
    raise ValueError("non-finite JSON number")


def _parse_float(value):
    number = float(value)
    if not math.isfinite(number):
        raise ValueError("non-finite JSON number")
    return number


def _request_ids(data, errors):
    roots = data.values() if isinstance(data, dict) else ()
    found = [item.get("request_id") for item in roots if isinstance(item, dict)]
    found.extend(item.get("request_id") for item in errors)
    return list(dict.fromkeys(item for item in found if _text(item) and item))


def _decoded_entity(raw):
    """对完整实体另做内容解码，原始字节和响应头始终保留不变。"""
    if raw.get("body_decoded"):
        return raw["body"]
    headers = [(item["name"].encode("latin-1"), item["value"].encode("latin-1")) for item in raw["headers"]]
    # 本地 Response 的 content 解码不发起网络请求，沿用 HTTPX 支持的编码。
    return httpx.Response(raw["status_code"], headers=headers, content=raw["body"]).content


def parse_response(raw, context, *, analyze=False):
    """返回完整失败信息；仅归类展示，不重试、不补偿、不改变上游请求。"""
    meta = {
        "trace_id": context.trace_id, "upstream_http_status": raw["status_code"],
        "outcome": "SUCCESS", "errors": [], "warnings": [], "attempt_count": 1,
        "mutation_outcome": "UNKNOWN" if context.mutation else "NOT_APPLICABLE",
        "data_state": "ABSENT", "raw_response": raw, "diagnostics_truncated": False,
        "retry": {"automatic_retry_allowed": False},
    }
    status = raw["status_code"]
    http_failure = not 200 <= status < 300
    payload = None
    try:
        payload = json.loads(_decoded_entity(raw), object_pairs_hook=_strict_object, parse_constant=_reject_constant, parse_float=_parse_float)
    except (ValueError, UnicodeError, RecursionError, httpx.DecodingError):
        if not http_failure:
            meta["errors"].append({"source": "UPSTREAM_HTTP", "kind": "UPSTREAM_PROTOCOL_ERROR", "message": "上游成功状态未返回合法 JSON；完整响应见 raw_response"})
    data = None
    if isinstance(payload, dict):
        errors = payload.get("errors")
        if isinstance(errors, list):
            meta["errors"].extend(_error(item, meta) for item in errors)
        elif errors is not None:
            meta["errors"].append({"source": "UPSTREAM_GRAPHQL", "kind": "UPSTREAM_PROTOCOL_ERROR", "message": "上游 errors 不是数组；完整响应见 raw_response"})
        data = payload.get("data")
        meta["data_state"] = "NULL" if "data" in payload and data is None else ("AVAILABLE" if isinstance(data, dict) else "ABSENT")
        if "data" in payload:
            meta["null_paths"] = list(_null_paths(data))
        _extensions(payload.get("extensions"), meta)
        if isinstance(data, dict) and context.operation not in data and not meta["errors"]:
            meta["errors"].append({"source": "UPSTREAM_GRAPHQL", "kind": "UPSTREAM_PROTOCOL_ERROR", "message": "上游 data 缺少请求根节点；完整响应见 raw_response"})
        elif isinstance(data, dict) and data.get(context.operation) is None:
            meta["data_state"] = "NULL"
        if not http_failure and not meta["errors"] and not isinstance(data, dict):
            meta["errors"].append({"source": "UPSTREAM_GRAPHQL", "kind": "UPSTREAM_PROTOCOL_ERROR", "message": "上游未返回 GraphQL data 对象；完整响应见 raw_response"})
    elif not http_failure and not meta["errors"]:
        meta["errors"].append({"source": "UPSTREAM_HTTP", "kind": "UPSTREAM_PROTOCOL_ERROR", "message": "上游 JSON 根节点不是对象；完整响应见 raw_response"})
    if http_failure:
        kind = {401: "AUTHENTICATION_FAILED", 403: "ACCESS_REJECTED", 429: "REQUEST_RATE_LIMIT", 503: "UNAVAILABLE", 504: "TRANSPORT_TIMEOUT"}.get(status, "UPSTREAM_HTTP_ERROR")
        message = payload.get("message") if isinstance(payload, dict) else payload
        if not _text(message):
            message = next((item["message"] for item in meta["errors"] if _text(item.get("message"))), f"ShipHero HTTP {status}")
        meta["errors"].append({"source": "UPSTREAM_HTTP", "kind": kind, "message": message})
    errors = meta["errors"]
    ids = _request_ids(data, errors)
    meta["upstream_request_ids"] = ids
    meta["errors_total"] = len(errors)
    payload_data = dict(data) if isinstance(data, dict) else {}
    payload_data["meta"] = meta
    if ids:
        payload_data["request_id"] = ids[0]
    result = {"code": 0, "msg": "success", "data": payload_data}
    count = response_count(data, context.operation, analyze=analyze)
    if count is not None:
        result["count"] = count
    if errors:
        # 原顺序完整保留，摘要只选一项，调用方可按自身规则处理全部错误。
        primary = len(errors) - 1 if http_failure else 0
        meta["primary_error_index"] = primary
        error = errors[primary]
        result["code"] = status if status in (401, 403, 429, 503, 504) and http_failure else ERROR_CODES.get(error.get("upstream_code"), (502, ""))[0]
        if not http_failure and _useful_data(data):
            result["code"] = 206
            meta["outcome"] = "PARTIAL"
        else:
            meta["outcome"] = "FAILURE"
        result["msg"] = error.get("message", "ShipHero 请求失败，完整响应见 data.meta.raw_response")
        meta["failure_phase"] = "READ" if http_failure else "PARSE"
        if context.mutation and not http_failure and errors and all(e.get("upstream_code") == 30 for e in errors) and not _useful_data(data):
            meta["mutation_outcome"] = "NOT_EXECUTED"
    elif context.mutation:
        meta["mutation_outcome"] = "ACKNOWLEDGED"
    if analyze and not errors:
        meta["data_state"] = "ANALYZE_ONLY"
    context.result = result
    return result


def failure_response(context=None, *, code=500, message="中转请求失败", source="PROXY", kind="INTERNAL_PROXY_ERROR", phase="ADMISSION", validation_errors=None, exception_type=None):
    """将失败转成应答，保留此前接收到的上游响应及全部已解析错误。"""
    context = context or ForwardContext()
    previous = context.result or {}
    previous_data = previous.get("data", {})
    meta = dict(previous_data.get("meta", {}))
    errors = list(meta.get("errors", []))
    error = {"source": source, "kind": kind, "message": message}
    if exception_type is not None:
        error["additional_extensions"] = {"exception_type": exception_type}
    if validation_errors is not None:
        # DRF 的数组项错误使用整数下标作字典键；JSON 对象键必须为字符串。
        # 保留全部消息、错误码及下标，不让本地校验失败再次触发应答编码失败。
        error["validation_errors"] = json.loads(json.dumps(validation_errors, ensure_ascii=False))
    errors.append(error)
    meta.update(trace_id=context.trace_id, outcome="FAILURE", errors=errors, errors_total=len(errors),
                primary_error_index=len(errors) - 1, failure_phase=phase,
                attempt_count=int(context.attempted), data_state="UNREPRESENTABLE" if phase in ("MAP", "ENCODE") else "ABSENT")
    meta.setdefault("warnings", [])
    meta.setdefault("diagnostics_truncated", False)
    meta.setdefault("retry", {"automatic_retry_allowed": False})
    # 已确认的成功或执行前拒绝，不因本地编码失败被改成未执行。
    meta.setdefault("mutation_outcome", ("NOT_SENT" if context.not_sent else "UNKNOWN") if context.mutation else "NOT_APPLICABLE")
    if context.raw_response is not None:
        meta["raw_response"] = context.raw_response
        meta["upstream_http_status"] = context.raw_response["status_code"]
    result = {"code": code, "msg": message, "data": {"meta": meta}}
    if previous_data.get("request_id"):
        result["data"]["request_id"] = previous_data["request_id"]
    return result
