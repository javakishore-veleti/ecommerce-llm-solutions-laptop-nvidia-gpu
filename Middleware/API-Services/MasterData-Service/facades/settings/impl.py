from facades.settings.interface import SettingsFacade
from facades.settings.tasks.fetch_recent_settings import FetchRecentSettingsTask
from facades.settings.tasks.fetch_settings_detail import FetchSettingsDetailTask
from facades.settings.tasks.create_settings import CreateSettingsTask
from facades.settings.tasks.fetch_purposes import FetchPurposesTask
from common.dtos.settings_dto import SettingsCtx
from common.constants.runtime_constants import RuntimeConstants
from common.otel.otel_factory import OtelFactory
from common.otel.otel_dtos import OtelSpanCtx, OtelMetricCtx
from common.logger import get_logger

logger = get_logger("facades.settings")

SERVICE_NAME = "MasterData-Service"
ASPECT = "settings"


class SettingsFacadeImpl(SettingsFacade):

    def __init__(self):
        self._fetch_recent_task = FetchRecentSettingsTask()
        self._fetch_detail_task = FetchSettingsDetailTask()
        self._create_task = CreateSettingsTask()
        self._fetch_purposes_task = FetchPurposesTask()
        self._otel = OtelFactory().lookup()

    def get_recent_settings(self, ctx: SettingsCtx) -> int:
        span_ctx = OtelSpanCtx()
        span_ctx.span_name = "facade.settings.get_recent"
        span_ctx.service_name = SERVICE_NAME
        span_ctx.layer = "facade"
        span_ctx.aspect = ASPECT
        span_ctx.operation = "get_recent"
        self._otel.start_span(span_ctx)

        result = self._fetch_purposes_task.execute(ctx)
        if result != RuntimeConstants.SUCCESS:
            span_ctx.result_code = result
            self._otel.end_span(span_ctx)
            return result

        result = self._fetch_recent_task.execute(ctx)

        span_ctx.result_code = result
        self._otel.end_span(span_ctx)
        return result

    def get_settings_by_id(self, ctx: SettingsCtx) -> int:
        span_ctx = OtelSpanCtx()
        span_ctx.span_name = "facade.settings.get_by_id"
        span_ctx.service_name = SERVICE_NAME
        span_ctx.layer = "facade"
        span_ctx.aspect = ASPECT
        span_ctx.operation = "get_by_id"
        span_ctx.attributes = {"settings.id": ctx.req.id or ""}
        self._otel.start_span(span_ctx)

        result = self._fetch_detail_task.execute(ctx)

        span_ctx.result_code = result
        self._otel.end_span(span_ctx)
        return result

    def create_settings(self, ctx: SettingsCtx) -> int:
        span_ctx = OtelSpanCtx()
        span_ctx.span_name = "facade.settings.create"
        span_ctx.service_name = SERVICE_NAME
        span_ctx.layer = "facade"
        span_ctx.aspect = ASPECT
        span_ctx.operation = "create"
        span_ctx.attributes = {"settings.purpose": ctx.req.purpose or ""}
        self._otel.start_span(span_ctx)

        result = self._create_task.execute(ctx)

        span_ctx.result_code = result
        self._otel.end_span(span_ctx)
        return result
