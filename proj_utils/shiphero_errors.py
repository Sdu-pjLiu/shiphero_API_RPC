class ShipHeroError(Exception):
    """承载转发失败证据，不触发重试、补偿或业务异常处理。"""

    def __init__(self, code, message, request_id="", *, phase="PARSE", kind="UPSTREAM_PROTOCOL_ERROR", source="TRANSPORT"):
        super().__init__(message)
        self.code = code
        self.request_id = request_id
        self.phase = phase
        self.kind = kind
        self.source = source
