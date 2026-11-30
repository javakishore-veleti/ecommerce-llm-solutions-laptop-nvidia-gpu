from facades.airflow_sync.interface import AirflowSyncFacade
from facades.airflow_sync.tasks.get_variables import GetVariablesTask
from facades.airflow_sync.tasks.sync_variables import SyncVariablesTask
from common.dtos.airflow_sync_dto import AirflowSyncCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger
from common.otel.otel_factory import OtelFactory
from common.otel.otel_dtos import OtelSpanCtx, OtelMetricCtx, OtelLogCtx

logger = get_logger("facades.airflow_sync")

SERVICE_NAME = "Workflows-Service"
ASPECT = "airflow_sync"


class AirflowSyncFacadeImpl(AirflowSyncFacade):

    def __init__(self):
        self._get_variables_task = GetVariablesTask()
        self._sync_variables_task = SyncVariablesTask()
        self._otel = OtelFactory().lookup()

    def get_variables(self, ctx: AirflowSyncCtx) -> int:
        logger.info("AirflowSyncFacade.get_variables")

        span_ctx = OtelSpanCtx()
        span_ctx.span_name = "airflow_sync.get_variables"
        span_ctx.service_name = SERVICE_NAME
        span_ctx.layer = "facade"
        span_ctx.aspect = ASPECT
        span_ctx.operation = "get_variables"
        span_ctx.attributes = {}
        self._otel.start_span(span_ctx)

        result = self._get_variables_task.execute(ctx)

        span_ctx.result_code = result
        if result != RuntimeConstants.SUCCESS:
            span_ctx.error_message = f"get_variables failed — result={result}"
        self._otel.end_span(span_ctx)

        metric_ctx = OtelMetricCtx()
        metric_ctx.metric_name = "airflow_sync_total"
        metric_ctx.metric_type = "counter"
        metric_ctx.value = 1
        metric_ctx.service_name = SERVICE_NAME
        metric_ctx.aspect = ASPECT
        metric_ctx.operation = "get_variables"
        metric_ctx.labels = {"result": str(result)}
        self._otel.record_metric(metric_ctx)

        log_ctx = OtelLogCtx()
        log_ctx.level = "INFO"
        log_ctx.message = f"AirflowSyncFacade.get_variables — end — result={result}"
        log_ctx.service_name = SERVICE_NAME
        log_ctx.aspect = ASPECT
        log_ctx.layer = "facade"
        log_ctx.operation = "get_variables"
        log_ctx.extra = {"result": result}
        self._otel.log(log_ctx)

        return result

    def sync_variables(self, ctx: AirflowSyncCtx) -> int:
        logger.info("AirflowSyncFacade.sync_variables")

        span_ctx = OtelSpanCtx()
        span_ctx.span_name = "airflow_sync.sync_variables"
        span_ctx.service_name = SERVICE_NAME
        span_ctx.layer = "facade"
        span_ctx.aspect = ASPECT
        span_ctx.operation = "sync_variables"
        span_ctx.attributes = {}
        self._otel.start_span(span_ctx)

        result = self._sync_variables_task.execute(ctx)

        span_ctx.result_code = result
        if result != RuntimeConstants.SUCCESS:
            span_ctx.error_message = f"sync_variables failed — result={result}"
        self._otel.end_span(span_ctx)

        metric_ctx = OtelMetricCtx()
        metric_ctx.metric_name = "airflow_sync_total"
        metric_ctx.metric_type = "counter"
        metric_ctx.value = 1
        metric_ctx.service_name = SERVICE_NAME
        metric_ctx.aspect = ASPECT
        metric_ctx.operation = "sync_variables"
        metric_ctx.labels = {"result": str(result)}
        self._otel.record_metric(metric_ctx)

        log_ctx = OtelLogCtx()
        log_ctx.level = "INFO"
        log_ctx.message = f"AirflowSyncFacade.sync_variables — end — result={result}"
        log_ctx.service_name = SERVICE_NAME
        log_ctx.aspect = ASPECT
        log_ctx.layer = "facade"
        log_ctx.operation = "sync_variables"
        log_ctx.extra = {"result": result}
        self._otel.log(log_ctx)

        return result

    def get_sync_status(self, ctx: AirflowSyncCtx) -> int:
        logger.info("AirflowSyncFacade.get_sync_status")

        span_ctx = OtelSpanCtx()
        span_ctx.span_name = "airflow_sync.get_sync_status"
        span_ctx.service_name = SERVICE_NAME
        span_ctx.layer = "facade"
        span_ctx.aspect = ASPECT
        span_ctx.operation = "get_sync_status"
        span_ctx.attributes = {}
        self._otel.start_span(span_ctx)

        from dao.objects_factory import DaoObjectsFactory
        from dao.airflow_sync.interface import AirflowSyncDao
        dao: AirflowSyncDao = DaoObjectsFactory().lookup(AirflowSyncDao)
        result = dao.get_last_synced_at(ctx)

        span_ctx.result_code = result
        if result != RuntimeConstants.SUCCESS:
            span_ctx.error_message = f"get_sync_status failed — result={result}"
        self._otel.end_span(span_ctx)

        metric_ctx = OtelMetricCtx()
        metric_ctx.metric_name = "airflow_sync_total"
        metric_ctx.metric_type = "counter"
        metric_ctx.value = 1
        metric_ctx.service_name = SERVICE_NAME
        metric_ctx.aspect = ASPECT
        metric_ctx.operation = "get_sync_status"
        metric_ctx.labels = {"result": str(result)}
        self._otel.record_metric(metric_ctx)

        log_ctx = OtelLogCtx()
        log_ctx.level = "INFO"
        log_ctx.message = f"AirflowSyncFacade.get_sync_status — end — result={result}"
        log_ctx.service_name = SERVICE_NAME
        log_ctx.aspect = ASPECT
        log_ctx.layer = "facade"
        log_ctx.operation = "get_sync_status"
        log_ctx.extra = {"result": result}
        self._otel.log(log_ctx)

        return result
