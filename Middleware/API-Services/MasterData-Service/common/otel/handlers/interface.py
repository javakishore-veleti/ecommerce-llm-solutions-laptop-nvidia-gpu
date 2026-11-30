from abc import ABC, abstractmethod
from common.otel.otel_dtos import OtelSpanCtx, OtelMetricCtx, OtelLogCtx


class OtelTracingHandler(ABC):

    @abstractmethod
    def start_span(self, ctx: OtelSpanCtx) -> int:
        pass

    @abstractmethod
    def end_span(self, ctx: OtelSpanCtx) -> int:
        pass


class OtelMetricsHandler(ABC):

    @abstractmethod
    def record_metric(self, ctx: OtelMetricCtx) -> int:
        pass


class OtelLoggingHandler(ABC):

    @abstractmethod
    def log(self, ctx: OtelLogCtx) -> int:
        pass
