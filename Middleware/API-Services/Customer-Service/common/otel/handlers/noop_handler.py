from common.otel.handlers.interface import OtelTracingHandler, OtelMetricsHandler, OtelLoggingHandler
from common.otel.otel_dtos import OtelSpanCtx, OtelMetricCtx, OtelLogCtx
from common.constants.runtime_constants import RuntimeConstants


class NoOpTracingHandler(OtelTracingHandler):

    def start_span(self, ctx: OtelSpanCtx) -> int:
        return RuntimeConstants.SUCCESS

    def end_span(self, ctx: OtelSpanCtx) -> int:
        return RuntimeConstants.SUCCESS


class NoOpMetricsHandler(OtelMetricsHandler):

    def record_metric(self, ctx: OtelMetricCtx) -> int:
        return RuntimeConstants.SUCCESS


class NoOpLoggingHandler(OtelLoggingHandler):

    def log(self, ctx: OtelLogCtx) -> int:
        return RuntimeConstants.SUCCESS
