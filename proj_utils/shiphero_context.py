"""每次 RPC 独立保存转发证据，供失败应答读取。"""

from contextvars import ContextVar
from dataclasses import dataclass, field
from typing import Any
from uuid import uuid4


@dataclass
class ForwardContext:
    trace_id: str = field(default_factory=lambda: uuid4().hex)
    operation: str = ""
    mutation: bool = False
    attempted: bool = False
    not_sent: bool = True
    phase: str = "ADMISSION"
    raw_response: dict[str, Any] | None = None
    result: dict[str, Any] | None = None
    deadline: float | None = None


forward_context: ContextVar[ForwardContext | None] = ContextVar(
    "shiphero_forward_context", default=None
)
