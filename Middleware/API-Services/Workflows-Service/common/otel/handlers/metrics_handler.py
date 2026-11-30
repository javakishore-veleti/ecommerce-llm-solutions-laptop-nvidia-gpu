from common.otel.handlers.interface import OtelMetricsHandler
from common.otel.otel_dtos import OtelMetricCtx
from common.otel.otel_config import OtelConfig
from common.constants.runtime_constants import RuntimeConstants

import logging

logger = logging.getLogger("otel.metrics")

_meter = None
_counters = {}
_histograms = {}


def _get_meter():
    global _meter
    if _meter is not None:
        return _meter
    try:
        from opentelemetry import metrics
        from opentelemetry.sdk.metrics import MeterProvider
        from opentelemetry.sdk.resources import Resource

        resource = Resource.create({"service.name": OtelConfig.OTEL_SERVICE_NAME})

        if OtelConfig.OTEL_METRICS_EXPORTER == "prometheus":
            from opentelemetry.exporter.prometheus import PrometheusMetricReader
            reader = PrometheusMetricReader()
            provider = MeterProvider(resource=resource, metric_readers=[reader])
        elif OtelConfig.OTEL_METRICS_EXPORTER == "otlp":
            from opentelemetry.exporter.otlp.proto.grpc.metric_exporter import OTLPMetricExporter
            from opentelemetry.sdk.metrics.export import PeriodicExportingMetricReader
            exporter = OTLPMetricExporter(endpoint=OtelConfig.OTEL_TRACING_ENDPOINT, insecure=True)
            reader = PeriodicExportingMetricReader(exporter)
            provider = MeterProvider(resource=resource, metric_readers=[reader])
        elif OtelConfig.OTEL_METRICS_EXPORTER == "console":
            from opentelemetry.sdk.metrics.export import ConsoleMetricExporter, PeriodicExportingMetricReader
            reader = PeriodicExportingMetricReader(ConsoleMetricExporter())
            provider = MeterProvider(resource=resource, metric_readers=[reader])
        else:
            provider = MeterProvider(resource=resource)

        metrics.set_meter_provider(provider)
        _meter = metrics.get_meter(OtelConfig.OTEL_SERVICE_NAME)
        logger.info("OTel metrics initialized — exporter=%s", OtelConfig.OTEL_METRICS_EXPORTER)
    except ImportError as e:
        logger.warning("OpenTelemetry metrics packages not installed — metrics disabled: %s", e)
        from opentelemetry import metrics
        _meter = metrics.get_meter(OtelConfig.OTEL_SERVICE_NAME)
    return _meter


def _get_counter(name: str):
    if name not in _counters:
        meter = _get_meter()
        _counters[name] = meter.create_counter(name)
    return _counters[name]


def _get_histogram(name: str):
    if name not in _histograms:
        meter = _get_meter()
        _histograms[name] = meter.create_histogram(name)
    return _histograms[name]


class PrometheusMetricsHandler(OtelMetricsHandler):

    def record_metric(self, ctx: OtelMetricCtx) -> int:
        try:
            labels = {
                "service": ctx.service_name,
                "aspect": ctx.aspect,
                "operation": ctx.operation,
                **ctx.labels,
            }
            if ctx.metric_type == "counter":
                counter = _get_counter(ctx.metric_name)
                counter.add(int(ctx.value), labels)
            elif ctx.metric_type == "histogram":
                histogram = _get_histogram(ctx.metric_name)
                histogram.record(ctx.value, labels)
            return RuntimeConstants.SUCCESS
        except Exception as e:
            logger.warning("PrometheusMetricsHandler.record_metric failed (non-fatal): %s", e)
            return RuntimeConstants.SUCCESS
