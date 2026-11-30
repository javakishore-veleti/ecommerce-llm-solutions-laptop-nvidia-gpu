from common.otel.otel_facade_interface import OtelFacade
from common.otel.otel_dtos import OtelSpanCtx, OtelMetricCtx, OtelLogCtx
from common.otel.otel_config import OtelConfig
from common.constants.runtime_constants import RuntimeConstants

import logging

logger = logging.getLogger("otel.facade")


class OtelFacadeImpl(OtelFacade):

    def __init__(self):
        # Tracing handler — toggle at startup
        if OtelConfig.OTEL_TRACING_ENABLED:
            from common.otel.handlers.tracing_handler import OtlpTracingHandler
            self._tracing = OtlpTracingHandler()
            logger.info("OTel tracing ENABLED — exporter=%s", OtelConfig.OTEL_TRACING_EXPORTER)
        else:
            from common.otel.handlers.noop_handler import NoOpTracingHandler
            self._tracing = NoOpTracingHandler()

        # Metrics handler — toggle at startup
        if OtelConfig.OTEL_METRICS_ENABLED:
            from common.otel.handlers.metrics_handler import PrometheusMetricsHandler
            self._metrics = PrometheusMetricsHandler()
            logger.info("OTel metrics ENABLED — exporter=%s", OtelConfig.OTEL_METRICS_EXPORTER)
        else:
            from common.otel.handlers.noop_handler import NoOpMetricsHandler
            self._metrics = NoOpMetricsHandler()

        # Logging handler — always active (format is toggled)
        from common.otel.handlers.logging_handler import StructuredLoggingHandler
        self._logging = StructuredLoggingHandler()

    def start_span(self, ctx: OtelSpanCtx) -> int:
        return self._tracing.start_span(ctx)

    def end_span(self, ctx: OtelSpanCtx) -> int:
        return self._tracing.end_span(ctx)

    def record_metric(self, ctx: OtelMetricCtx) -> int:
        return self._metrics.record_metric(ctx)

    def log(self, ctx: OtelLogCtx) -> int:
        return self._logging.log(ctx)
