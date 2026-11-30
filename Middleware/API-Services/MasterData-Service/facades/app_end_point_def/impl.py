from facades.app_end_point_def.interface import AppEndPointDefFacade
from facades.app_end_point_def.tasks.fetch_recent_app_end_point_defs import FetchRecentAppEndPointDefsTask
from facades.app_end_point_def.tasks.fetch_app_end_point_def_by_id import FetchAppEndPointDefByIdTask
from facades.app_end_point_def.tasks.create_app_end_point_def import CreateAppEndPointDefTask
from common.dtos.app_end_point_def_dto import AppEndPointDefCtx
from common.otel.otel_factory import OtelFactory
from common.otel.otel_dtos import OtelSpanCtx, OtelMetricCtx
from common.logger import get_logger

logger = get_logger("facades.app_end_point_def")

SERVICE_NAME = "MasterData-Service"
ASPECT = "app_end_point_def"


class AppEndPointDefFacadeImpl(AppEndPointDefFacade):

    def __init__(self):
        self._fetch_recent_task = FetchRecentAppEndPointDefsTask()
        self._fetch_by_id_task = FetchAppEndPointDefByIdTask()
        self._create_task = CreateAppEndPointDefTask()
        self._otel = OtelFactory().lookup()

    def get_recent_app_end_point_defs(self, ctx: AppEndPointDefCtx) -> int:
        span_ctx = OtelSpanCtx()
        span_ctx.span_name = "facade.app_end_point_def.get_recent"
        span_ctx.service_name = SERVICE_NAME
        span_ctx.layer = "facade"
        span_ctx.aspect = ASPECT
        span_ctx.operation = "get_recent"
        span_ctx.attributes = {"limit": ctx.req.limit}
        self._otel.start_span(span_ctx)

        result = self._fetch_recent_task.execute(ctx)

        metric_ctx = OtelMetricCtx()
        metric_ctx.metric_name = "app_end_point_def_queries_total"
        metric_ctx.metric_type = "counter"
        metric_ctx.value = 1
        metric_ctx.service_name = SERVICE_NAME
        metric_ctx.aspect = ASPECT
        metric_ctx.operation = "get_recent"
        self._otel.record_metric(metric_ctx)

        span_ctx.result_code = result
        self._otel.end_span(span_ctx)
        return result

    def get_app_end_point_def_by_id(self, ctx: AppEndPointDefCtx) -> int:
        span_ctx = OtelSpanCtx()
        span_ctx.span_name = "facade.app_end_point_def.get_by_id"
        span_ctx.service_name = SERVICE_NAME
        span_ctx.layer = "facade"
        span_ctx.aspect = ASPECT
        span_ctx.operation = "get_by_id"
        span_ctx.attributes = {"endpoint.id": ctx.req.id}
        self._otel.start_span(span_ctx)

        result = self._fetch_by_id_task.execute(ctx)

        span_ctx.result_code = result
        self._otel.end_span(span_ctx)
        return result

    def create_app_end_point_def(self, ctx: AppEndPointDefCtx) -> int:
        span_ctx = OtelSpanCtx()
        span_ctx.span_name = "facade.app_end_point_def.create"
        span_ctx.service_name = SERVICE_NAME
        span_ctx.layer = "facade"
        span_ctx.aspect = ASPECT
        span_ctx.operation = "create"
        span_ctx.attributes = {"endpoint.name": ctx.req.name or ""}
        self._otel.start_span(span_ctx)

        result = self._create_task.execute(ctx)

        span_ctx.result_code = result
        self._otel.end_span(span_ctx)
        return result
