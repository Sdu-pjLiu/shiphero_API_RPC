"""将请求校验、网络和映射失败转换为同类型 RPC 应答，不代做业务处置。"""

import asyncio
from collections.abc import Awaitable, Callable
from functools import wraps
from time import monotonic
from typing import Any

from rest_framework.exceptions import ValidationError

from proj_utils.shiphero_context import ForwardContext, forward_context
from proj_utils.shiphero_errors import ShipHeroError
from proj_utils.shiphero_logging import log_event
from proj_utils.shiphero_response import failure_response
from proj_utils.shiphero_timeouts import timeout_policy


def forward_rpc_errors(
    response_serializer: Any, *, operation: str, mutation: bool
) -> Callable[[Callable[..., Awaitable[Any]]], Callable[..., Awaitable[Any]]]:
    """所有 unary RPC 的失败应答边界；取消和断开的 RPC 仍遵循传输层语义。"""

    def decorate(
        method: Callable[..., Awaitable[Any]],
    ) -> Callable[..., Awaitable[Any]]:
        @wraps(method)
        async def wrapped(self: Any, request: Any, context: Any) -> Any:
            state = ForwardContext(operation=operation, mutation=mutation)
            binding = forward_context.set(state)
            started = monotonic()
            response = None
            outcome = "error"
            log_event("rpc.request", method=method.__name__, payload=request)
            try:
                remaining = (
                    context.time_remaining()
                    if callable(getattr(context, "time_remaining", None))
                    else None
                )
                budget = timeout_policy().budget(remaining)
                state.deadline = monotonic() + budget
                if budget <= 0:
                    result = failure_response(
                        state,
                        code=504,
                        message="RPC 剩余时间不足，未发送 ShipHero 请求",
                        kind="RPC_TIMEOUT",
                    )
                else:
                    async with asyncio.timeout_at(state.deadline):
                        response = await method(self, request, context)
                        outcome = "returned"
                        return response
            except asyncio.CancelledError:
                outcome = "cancelled"
                raise
            except TimeoutError:
                result = failure_response(
                    state,
                    code=504,
                    message="RPC 转发总时限已到，业务处置由调用方决定",
                    kind="RPC_TIMEOUT",
                    phase=state.phase,
                )
            except ValidationError as exc:
                result = failure_response(
                    state,
                    code=400,
                    message="请求参数校验失败",
                    kind="VALIDATION_ERROR",
                    validation_errors=exc.get_full_details(),
                )
            except ShipHeroError as exc:
                result = failure_response(
                    state,
                    code=exc.code,
                    message=str(exc),
                    source=exc.source,
                    kind=exc.kind,
                    phase=exc.phase,
                )
            except Exception as exc:  # noqa: BLE001
                # RPC 边界捕获未知异常；仍保留已有执行证据，不冒充上游未执行。
                result = failure_response(
                    state,
                    code=500,
                    message=(
                        "强类型应答转换失败，已接收的完整上游响应见 data.meta.raw_response"
                        if state.raw_response is not None
                        else "中转请求失败，业务处置由调用方决定"
                    ),
                    kind=(
                        "RESPONSE_ENCODING_UNSUPPORTED"
                        if state.raw_response is not None
                        else "INTERNAL_PROXY_ERROR"
                    ),
                    phase="ENCODE" if state.raw_response is not None else state.phase,
                    exception_type=type(exc).__name__,
                )
            finally:
                # 正常应答和取消在此记录，失败回退应答在下方完成序列化后记录。
                if response is not None or outcome == "cancelled":
                    log_event(
                        "rpc.response",
                        method=method.__name__,
                        outcome=outcome,
                        payload=response,
                        duration_ms=round((monotonic() - started) * 1000, 3),
                    )
                forward_context.reset(binding)
            # 回退应答不包含无法映射的业务字段，原始响应实体完整保留。
            binding = forward_context.set(state)
            try:
                response = await response_serializer(instance=result).amessage
                outcome = "returned"
                return response
            except asyncio.CancelledError:
                outcome = "cancelled"
                raise
            finally:
                log_event(
                    "rpc.response",
                    method=method.__name__,
                    outcome=outcome,
                    payload=response,
                    duration_ms=round((monotonic() - started) * 1000, 3),
                )
                forward_context.reset(binding)

        return wrapped

    return decorate
