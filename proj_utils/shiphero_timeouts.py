"""统一 RPC 总预算、HTTP 阶段超时及应答预留时间，单位均为秒。"""

import math
from dataclasses import dataclass
from typing import Any

import httpx


@dataclass(frozen=True)
class TimeoutPolicy:
    """限制单次转发，不延长调用方给出的 deadline。"""

    total: float = 60.0
    connect: float = 5.0
    read: float = 15.0
    write: float = 15.0
    pool: float = 5.0
    response_reserve: float = 0.25

    def __post_init__(self) -> None:
        """拒绝无限、零或负数，避免错误配置关闭超时。"""
        for name in ("total", "connect", "read", "write", "pool", "response_reserve"):
            value = getattr(self, name)
            if not math.isfinite(value) or value <= 0:
                raise ValueError(f"ShipHero {name} 超时必须是有限正数")
        if self.response_reserve >= self.total:
            raise ValueError("ShipHero 应答预留时间必须小于 RPC 总时限")

    def budget(self, client_remaining: float | None) -> float:
        """从较短的服务端或客户端时限中预留应答时间。"""
        limit = (
            self.total
            if client_remaining is None
            else min(self.total, client_remaining)
        )
        return max(0.0, limit - self.response_reserve)

    def http_timeout(self, remaining: float) -> httpx.Timeout:
        """每个 HTTP 阶段均不得超过当前剩余总预算。"""
        return httpx.Timeout(
            connect=min(self.connect, remaining),
            read=min(self.read, remaining),
            write=min(self.write, remaining),
            pool=min(self.pool, remaining),
        )


def timeout_policy(config: Any = None) -> TimeoutPolicy:
    """读取 Django 环境配置，测试可注入独立配置对象。"""
    if config is None:
        from django.conf import settings

        config = settings
    return TimeoutPolicy(
        total=float(config.SHIPHERO_RPC_TIMEOUT_SECONDS),
        connect=float(config.SHIPHERO_HTTP_CONNECT_TIMEOUT_SECONDS),
        read=float(config.SHIPHERO_HTTP_READ_TIMEOUT_SECONDS),
        write=float(config.SHIPHERO_HTTP_WRITE_TIMEOUT_SECONDS),
        pool=float(config.SHIPHERO_HTTP_POOL_TIMEOUT_SECONDS),
        response_reserve=float(config.SHIPHERO_RESPONSE_RESERVE_SECONDS),
    )
