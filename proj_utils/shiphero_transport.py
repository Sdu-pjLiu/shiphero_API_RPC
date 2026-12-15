"""可取消的单次 HTTP 转发，保留完整或已接收的上游实体。"""

import asyncio
import os
from time import monotonic
from typing import Any
from weakref import WeakKeyDictionary

import httpx

from proj_utils.shiphero_context import forward_context
from proj_utils.shiphero_errors import ShipHeroError
from proj_utils.shiphero_logging import log_event
from proj_utils.shiphero_timeouts import timeout_policy

_clients: WeakKeyDictionary[asyncio.AbstractEventLoop, httpx.AsyncClient] = (
    WeakKeyDictionary()
)
_pid = os.getpid()


def get_client() -> httpx.AsyncClient:
    """每个进程和事件循环复用一个异步连接池，避免跨循环复用连接。"""
    global _pid
    if _pid != os.getpid():
        _clients.clear()
        _pid = os.getpid()
    loop = asyncio.get_running_loop()
    client = _clients.get(loop)
    if client is None or client.is_closed:
        policy = timeout_policy()
        client = httpx.AsyncClient(
            timeout=policy.http_timeout(policy.total),
            limits=httpx.Limits(max_connections=100, max_keepalive_connections=20),
            follow_redirects=False,
        )
        _clients[loop] = client
    return client


async def close_client() -> None:
    """服务退出时释放当前事件循环的连接池。"""
    client = _clients.pop(asyncio.get_running_loop(), None)
    if client is not None:
        await client.aclose()


async def post(
    endpoint: str, token: str, query: str, variables: dict[str, Any]
) -> dict[str, Any]:
    """单次转发；取消会关闭本地流，不能撤销 ShipHero 已接收的写入。"""
    context = forward_context.get()
    policy = timeout_policy()
    remaining = (
        policy.total
        if context is None or context.deadline is None
        else context.deadline - monotonic()
    )
    if remaining <= 0:
        raise ShipHeroError(
            504,
            "RPC 剩余时间不足，未发送 ShipHero 请求",
            phase="ADMISSION",
            kind="RPC_TIMEOUT",
            source="PROXY",
        )
    if context is not None:
        context.attempted = True
        context.not_sent = False
        context.phase = "CONNECT"
    raw = None
    chunks = bytearray()
    started = monotonic()
    outcome = "error"
    log_event(
        "shiphero.request",
        method="POST",
        endpoint=endpoint,
        query=query,
        variables=variables,
    )
    try:
        async with get_client().stream(
            "POST",
            endpoint,
            headers={"Authorization": f"Bearer {token}"},
            json={"query": query, "variables": variables},
            timeout=policy.http_timeout(remaining),
        ) as response:
            raw = {
                "status_code": response.status_code,
                "headers": [
                    {"name": name.decode("latin-1"), "value": value.decode("latin-1")}
                    for name, value in response.headers.raw
                ],
                "body": b"",
                "body_decoded": False,
                "body_complete": False,
                "http_version": response.http_version,
                "reason_phrase": response.reason_phrase,
            }
            if context is not None:
                context.raw_response = raw
                context.phase = "READ"
            async for chunk in response.aiter_raw():
                chunks.extend(chunk)
            raw["body_complete"] = True
            outcome = "received"
    except asyncio.CancelledError:
        outcome = "cancelled"
        raise
    except httpx.TimeoutException as exc:
        phase, kind, code = "READ", "TRANSPORT_TIMEOUT", 504
        if isinstance(exc, httpx.PoolTimeout):
            phase, kind, code = "ADMISSION", "LOCAL_POOL_TIMEOUT", 503
        elif isinstance(exc, httpx.ConnectTimeout):
            phase = "CONNECT"
        elif isinstance(exc, httpx.WriteTimeout):
            phase = "WRITE"
        if context is not None and isinstance(
            exc, (httpx.PoolTimeout, httpx.ConnectTimeout)
        ):
            context.not_sent = True
        raise ShipHeroError(
            code,
            "ShipHero 请求超时",
            phase=phase,
            kind=kind,
            source="PROXY" if isinstance(exc, httpx.PoolTimeout) else "TRANSPORT",
        ) from exc
    except httpx.RequestError as exc:
        phase = (
            "CONNECT"
            if isinstance(exc, httpx.ConnectError)
            else ("WRITE" if isinstance(exc, httpx.WriteError) else "READ")
        )
        if context is not None and isinstance(exc, httpx.ConnectError):
            context.not_sent = True
        raise ShipHeroError(
            502, "ShipHero 网络传输失败", phase=phase, kind="TRANSPORT_CONNECTION_ERROR"
        ) from exc
    finally:
        if raw is not None:
            raw["body"] = bytes(chunks)
        log_event(
            "shiphero.response",
            outcome=outcome,
            raw_response=raw,
            duration_ms=round((monotonic() - started) * 1000, 3),
        )
    assert raw is not None
    return raw
