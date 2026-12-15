"""四阶段调用日志；字段脱敏只影响日志，不改变请求或应答。"""

import base64
import json
import logging
import re
from collections.abc import Callable, Mapping
from typing import Any

from django.conf import settings
from google.protobuf.json_format import MessageToDict
from google.protobuf.message import Message

from proj_utils.shiphero_context import forward_context

logger = logging.getLogger("shiphero.gateway")
_SECRET_KEYS = {
    "authorization",
    "cookie",
    "setcookie",
    "password",
    "newpassword",
    "token",
    "accesstoken",
    "refreshtoken",
    "apikey",
    "clientsecret",
    "email",
    "phone",
    "phonenumber",
}


def _safe(value: Any) -> Any:
    """转换 Proto 并递归脱敏，原始 HTTP 实体仅输出解码后的副本。"""
    if isinstance(value, Message):
        value = MessageToDict(value, preserving_proto_field_name=True)
    if isinstance(value, Mapping):
        if "body" in value and "body_complete" in value:
            from proj_utils.shiphero_response import _decoded_entity

            raw = dict(value)
            try:
                if isinstance(raw["body"], str):
                    raw["body"] = base64.b64decode(raw["body"], validate=True)
                decode: Callable[[dict[str, Any]], bytes] = _decoded_entity
                entity = decode(raw).decode("utf-8")
                try:
                    body = json.loads(entity)
                except ValueError:
                    # 无法结构化脱敏的文本或二进制不写入日志。
                    body = "[非 JSON 响应已省略；原始实体见 RPC data.meta.raw_response.body]"
            except Exception:  # noqa: BLE001
                body = "[响应无法解码；原始实体见 RPC data.meta.raw_response.body]"
            value = {**value, "body": body}
        if "name" in value and "value" in value:
            name = re.sub(r"[^a-z0-9]", "", str(value["name"]).lower())
            if name in _SECRET_KEYS:
                return {"name": value["name"], "value": "[REDACTED]"}
        return {
            str(key): (
                "[REDACTED]"
                if re.sub(r"[^a-z0-9]", "", str(key).lower()) in _SECRET_KEYS
                else _safe(item)
            )
            for key, item in value.items()
        }
    if isinstance(value, (list, tuple)):
        return [_safe(item) for item in value]
    if isinstance(value, str):
        token = getattr(settings, "SHIPHERO_ACCESS_TOKEN", "")
        if token:
            value = value.replace(token, "[REDACTED]")
        value = re.sub(r"(?i)Bearer\s+[^\s\"']+", "Bearer [REDACTED]", value)
        return re.sub(
            r"eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+", "[REDACTED]", value
        )
    if value is None or isinstance(value, (bool, int, float)):
        return value
    return "[不可记录的类型]"


def log_event(event: str, **details: Any) -> None:
    """输出一行 JSON；日志处理失败不得改变 RPC、异常或取消语义。"""
    if not getattr(settings, "SHIPHERO_LOG_ENABLED", True) or not logger.isEnabledFor(
        logging.INFO
    ):
        return
    try:
        state = forward_context.get()
        record = {
            "event": event,
            "trace_id": state.trace_id if state else None,
            "operation": state.operation if state else None,
            "details": _safe(details),
        }
        logger.info(json.dumps(record, ensure_ascii=False, separators=(",", ":")))
    except Exception:  # noqa: BLE001
        # 不输出原始异常内容，以免日志异常再次暴露敏感数据。
        try:
            logger.warning('{"event":"logging.failed"}')
        except Exception:  # noqa: BLE001, S110
            pass
