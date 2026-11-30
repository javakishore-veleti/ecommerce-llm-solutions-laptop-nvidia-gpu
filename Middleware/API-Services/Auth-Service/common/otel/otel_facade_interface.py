from abc import ABC, abstractmethod
from common.otel.otel_dtos import OtelSpanCtx, OtelMetricCtx, OtelLogCtx


class OtelFacade(ABC):

    @abstractmethod
    def start_span(self, ctx: OtelSpanCtx) -> int:
        pass

    @abstractmethod
    def end_span(self, ctx: OtelSpanCtx) -> int:
        pass

    @abstractmethod
    def record_metric(self, ctx: OtelMetricCtx) -> int:
        pass

    @abstractmethod
    def log(self, ctx: OtelLogCtx) -> int:
        pass
