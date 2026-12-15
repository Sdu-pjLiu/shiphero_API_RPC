# 向 ShipHero 发送带身份凭证的 GraphQL 请求，处理网络和接口异常。
import json
from http.client import HTTPException
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


class ShipHeroError(Exception):
    def __init__(self, code, message, request_id=""):
        super().__init__(message)
        self.code = code
        self.request_id = request_id


class ShipHeroClient:
    endpoint = "https://public-api.shiphero.com/graphql"

    def __init__(self, token):
        self.token = token.strip()

    def execute(self, query, variables):
        if not self.token:
            raise ShipHeroError(500, "未配置 SHIPHERO_ACCESS_TOKEN")
        request = Request(
            self.endpoint,
            data=json.dumps({"query": query, "variables": variables}).encode(),
            headers={"Authorization": f"Bearer {self.token}", "Content-Type": "application/json"},
        )
        # HTTP 错误也可能带有 GraphQL JSON，保留状态码和上游错误信息。
        status = None
        try:
            try:
                response = urlopen(request, timeout=15)
            except HTTPError as exc:
                status = exc.code
                response = exc
            with response:
                payload = json.load(response)
        except (TimeoutError, URLError) as exc:
            if isinstance(getattr(exc, "reason", exc), TimeoutError):
                raise ShipHeroError(504, "ShipHero 请求超时") from exc
            raise ShipHeroError(502, "无法连接 ShipHero") from exc
        except (OSError, HTTPException, ValueError) as exc:
            if status:
                raise ShipHeroError(status, f"ShipHero HTTP {status}") from exc
            raise ShipHeroError(502, "ShipHero 响应异常") from exc

        errors = payload.get("errors") if isinstance(payload, dict) else None
        if errors or status:
            error = errors[0] if isinstance(errors, list) and errors else {}
            message = error.get("message") if isinstance(error, dict) else None
            request_id = error.get("request_id") if isinstance(error, dict) else None
            fallback = f"ShipHero HTTP {status}" if status else "GraphQL 查询失败"
            raise ShipHeroError(status or 502, message or fallback, request_id or "")
        if not isinstance(payload, dict):
            raise ShipHeroError(502, "ShipHero 响应格式错误")
        return payload.get("data") or {}
