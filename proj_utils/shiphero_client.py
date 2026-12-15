# 向 ShipHero 发送带身份凭证的 GraphQL 请求，处理网络和接口异常。
import asyncio
from time import monotonic
from typing import Any

from proj_utils.shiphero_context import ForwardContext, forward_context
from proj_utils.shiphero_errors import ShipHeroError
from proj_utils.shiphero_response import (
    document_operation,
    failure_response,
    parse_response,
)
from proj_utils.shiphero_timeouts import timeout_policy


async def post_query(
    endpoint: str, token: str, query: str, variables: dict[str, Any]
) -> dict[str, Any]:
    """通过进程共享连接池发送原始文档，凭证仅用于当前请求。"""
    from proj_utils.shiphero_transport import post

    return await post(endpoint, token, query, variables)


class ShipHeroClient:
    endpoint = "https://public-api.shiphero.com/graphql"

    def __init__(self, token: str | None) -> None:
        self.token = (token or "").strip()

    async def execute(self, query: str, variables: dict[str, Any]) -> dict[str, Any]:
        """成功或失败均返回同一信封，原始响应交给调用方决定如何处理。"""
        context = forward_context.get()
        owned = context is None
        context = context or ForwardContext()
        if context.deadline is None:
            context.deadline = monotonic() + timeout_policy().budget(None)
        binding = forward_context.set(context) if owned else None
        result: dict[str, Any]
        try:
            context.operation, context.mutation = document_operation(query)
            if not self.token:
                result = failure_response(
                    context,
                    message="未配置 SHIPHERO_ACCESS_TOKEN",
                    kind="PROXY_CONFIG_ERROR",
                )
                context.result = result
                return result
            if context.deadline <= monotonic():
                result = failure_response(
                    context,
                    code=504,
                    message="RPC 剩余时间不足，未发送 ShipHero 请求",
                    kind="RPC_TIMEOUT",
                )
                return result
            async with asyncio.timeout_at(context.deadline):
                raw = await post_query(self.endpoint, self.token, query, variables)
            context.raw_response = raw
            context.phase = "PARSE"
            result = parse_response(
                raw, context, analyze=variables.get("analyze") is True
            )
            return result
        except TimeoutError:
            result = failure_response(
                context,
                code=504,
                message="RPC 转发总时限已到，业务处置由调用方决定",
                kind="RPC_TIMEOUT",
                phase=context.phase,
            )
            context.result = result
            return result
        except ShipHeroError as exc:
            result = failure_response(
                context,
                code=exc.code,
                message=str(exc),
                source=exc.source,
                kind=exc.kind,
                phase=exc.phase,
                exception_type=type(exc.__cause__ or exc).__name__,
            )
            context.result = result
            return result
        except (ValueError, TypeError, RecursionError, OverflowError) as exc:
            if context.raw_response is None:
                raise
            result = failure_response(
                context,
                code=502,
                message="上游响应无法完全映射；完整原始响应已转发",
                source="UPSTREAM_HTTP",
                kind="UPSTREAM_PROTOCOL_ERROR",
                phase="PARSE",
                exception_type=type(exc).__name__,
            )
            context.result = result
            return result
        finally:
            if binding is not None:
                forward_context.reset(binding)
