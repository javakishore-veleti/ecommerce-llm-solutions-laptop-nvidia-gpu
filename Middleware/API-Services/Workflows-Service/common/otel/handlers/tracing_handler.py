from common.otel.handlers.interface import OtelTracingHandler
from common.otel.otel_dtos import OtelSpanCtx
from common.otel.otel_config import OtelConfig
from common.constants.runtime_constants import RuntimeConstants

import logging

logger = logging.getLogger("otel.tracing")

_tracer = None


def _get_tracer():
    global _tracer
    if _tracer is not None:
        return _tracer
    try:
        from opentelemetry import trace
        from opentelemetry.sdk.trace import TracerProvider
        from opentelemetry.sdk.resources import Resource
        from opentelemetry.sdk.trace.export import BatchSpanProcessor

        resource = Resource.create({"service.name": OtelConfig.OTEL_SERVICE_NAME})
        provider = TracerProvider(resource=resource)

        if OtelConfig.OTEL_TRACING_EXPORTER == "otlp":
            from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
            exporter = OTLPSpanExporter(endpoint=OtelConfig.OTEL_TRACING_ENDPOINT, insecure=True)
        elif OtelConfig.OTEL_TRACING_EXPORTER == "console":
            from opentelemetry.sdk.trace.export import ConsoleSpanExporter
            exporter = ConsoleSpanExporter()
        else:
            from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
            exporter = OTLPSpanExporter(endpoint=OtelConfig.OTEL_TRACING_ENDPOINT, insecure=True)

        provider.add_span_processor(BatchSpanProcessor(exporter))
        trace.set_tracer_provider(provider)
        _tracer = trace.get_tracer(OtelConfig.OTEL_SERVICE_NAME)
        logger.info("OTel tracing initialized — exporter=%s endpoint=%s",
                     OtelConfig.OTEL_TRACING_EXPORTER, OtelConfig.OTEL_TRACING_ENDPOINT)
    except ImportError as e:
        logger.warning("OpenTelemetry tracing packages not installed — tracing disabled: %s", e)
        from opentelemetry import trace
        _tracer = trace.get_tracer(OtelConfig.OTEL_SERVICE_NAME)
    return _tracer


class OtlpTracingHandler(OtelTracingHandler):

    def start_span(self, ctx: OtelSpanCtx) -> int:
        try:
            tracer = _get_tracer()
            span = tracer.start_span(ctx.span_name)
            span.set_attribute("service.name", ctx.service_name)
            span.set_attribute("layer", ctx.layer)
            span.set_attribute("aspect", ctx.aspect)
            span.set_attribute("operation", ctx.operation)
            for k, v in ctx.attributes.items():
                span.set_attribute(k, v)
            ctx.span_ref = span
            return RuntimeConstants.SUCCESS
        except Exception as e:
            logger.warning("OtlpTracingHandler.start_span failed (non-fatal): %s", e)
            return RuntimeConstants.SUCCESS

    def end_span(self, ctx: OtelSpanCtx) -> int:
        try:
            if ctx.span_ref is not None:
                if ctx.result_code is not None:
                    ctx.span_ref.set_attribute("result.code", ctx.result_code)
                if ctx.error_message:
                    ctx.span_ref.set_attribute("error.message", ctx.error_message)
                    ctx.span_ref.set_status(
                        __import__("opentelemetry.trace", fromlist=["StatusCode"]).StatusCode.ERROR,
                        ctx.error_message,
                    )
                ctx.span_ref.end()
            return RuntimeConstants.SUCCESS
        except Exception as e:
            logger.warning("OtlpTracingHandler.end_span failed (non-fatal): %s", e)
            return RuntimeConstants.SUCCESS
