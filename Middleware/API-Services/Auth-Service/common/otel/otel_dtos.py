from typing import Any, Optional


class OtelSpanCtx:
    def __init__(self):
        self.span_name: str = ""
        self.service_name: str = ""
        self.layer: str = ""
        self.aspect: str = ""
        self.operation: str = ""
        self.attributes: dict = {}
        self.result_code: Optional[int] = None
        self.error_message: Optional[str] = None
        self.span_ref: Any = None


class OtelMetricCtx:
    def __init__(self):
        self.metric_name: str = ""
        self.metric_type: str = "counter"
        self.value: float = 0
        self.labels: dict = {}
        self.service_name: str = ""
        self.aspect: str = ""
        self.operation: str = ""


class OtelLogCtx:
    def __init__(self):
        self.level: str = "INFO"
        self.message: str = ""
        self.service_name: str = ""
        self.aspect: str = ""
        self.layer: str = ""
        self.operation: str = ""
        self.extra: dict = {}
