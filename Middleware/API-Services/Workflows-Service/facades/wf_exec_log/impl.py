from facades.wf_exec_log.interface import WfExecLogFacade
from facades.wf_exec_log.tasks.create_wf_exec_log import CreateWfExecLogTask
from facades.wf_exec_log.tasks.update_wf_exec_log import UpdateWfExecLogTask
from facades.wf_exec_log.tasks.fetch_recent_wf_exec_logs import FetchRecentWfExecLogsTask
from facades.wf_exec_log.tasks.fetch_wf_exec_log_by_id import FetchWfExecLogByIdTask
from common.dtos.wf_exec_log_dto import WfExecLogCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger
from common.otel.otel_factory import OtelFactory
from common.otel.otel_dtos import OtelSpanCtx, OtelMetricCtx, OtelLogCtx

logger = get_logger("facades.wf_exec_log")

SERVICE_NAME = "Workflows-Service"
ASPECT = "wf_exec_log"


class WfExecLogFacadeImpl(WfExecLogFacade):

    def __init__(self):
        self._create_task = CreateWfExecLogTask()
        self._update_task = UpdateWfExecLogTask()
        self._fetch_recent_task = FetchRecentWfExecLogsTask()
        self._fetch_by_id_task = FetchWfExecLogByIdTask()
        self._otel = OtelFactory().lookup()

    def create_wf_exec_log(self, ctx: WfExecLogCtx) -> int:
        logger.info("WfExecLogFacade.create — wf_id=%s", ctx.req.wf_id)

        span_ctx = OtelSpanCtx()
        span_ctx.span_name = "wf_exec_log.create_wf_exec_log"
        span_ctx.service_name = SERVICE_NAME
        span_ctx.layer = "facade"
        span_ctx.aspect = ASPECT
        span_ctx.operation = "create_wf_exec_log"
        span_ctx.attributes = {"wf_id": ctx.req.wf_id or ""}
        self._otel.start_span(span_ctx)

        result = self._create_task.execute(ctx)

        span_ctx.result_code = result
        if result != RuntimeConstants.SUCCESS:
            span_ctx.error_message = f"create_wf_exec_log failed — result={result}"
        self._otel.end_span(span_ctx)

        metric_ctx = OtelMetricCtx()
        metric_ctx.metric_name = "wf_exec_log_queries_total"
        metric_ctx.metric_type = "counter"
        metric_ctx.value = 1
        metric_ctx.service_name = SERVICE_NAME
        metric_ctx.aspect = ASPECT
        metric_ctx.operation = "create_wf_exec_log"
        metric_ctx.labels = {"result": str(result)}
        self._otel.record_metric(metric_ctx)

        log_ctx = OtelLogCtx()
        log_ctx.level = "INFO"
        log_ctx.message = f"WfExecLogFacade.create — end — wf_id={ctx.req.wf_id} result={result}"
        log_ctx.service_name = SERVICE_NAME
        log_ctx.aspect = ASPECT
        log_ctx.layer = "facade"
        log_ctx.operation = "create_wf_exec_log"
        log_ctx.extra = {"wf_id": ctx.req.wf_id or "", "result": result}
        self._otel.log(log_ctx)

        return result

    def update_wf_exec_log(self, ctx: WfExecLogCtx) -> int:
        logger.info("WfExecLogFacade.update — id=%s", ctx.req.id)

        span_ctx = OtelSpanCtx()
        span_ctx.span_name = "wf_exec_log.update_wf_exec_log"
        span_ctx.service_name = SERVICE_NAME
        span_ctx.layer = "facade"
        span_ctx.aspect = ASPECT
        span_ctx.operation = "update_wf_exec_log"
        span_ctx.attributes = {"id": str(ctx.req.id) if ctx.req.id is not None else ""}
        self._otel.start_span(span_ctx)

        result = self._update_task.execute(ctx)

        span_ctx.result_code = result
        if result != RuntimeConstants.SUCCESS:
            span_ctx.error_message = f"update_wf_exec_log failed — result={result}"
        self._otel.end_span(span_ctx)

        metric_ctx = OtelMetricCtx()
        metric_ctx.metric_name = "wf_exec_log_queries_total"
        metric_ctx.metric_type = "counter"
        metric_ctx.value = 1
        metric_ctx.service_name = SERVICE_NAME
        metric_ctx.aspect = ASPECT
        metric_ctx.operation = "update_wf_exec_log"
        metric_ctx.labels = {"result": str(result)}
        self._otel.record_metric(metric_ctx)

        log_ctx = OtelLogCtx()
        log_ctx.level = "INFO"
        log_ctx.message = f"WfExecLogFacade.update — end — id={ctx.req.id} result={result}"
        log_ctx.service_name = SERVICE_NAME
        log_ctx.aspect = ASPECT
        log_ctx.layer = "facade"
        log_ctx.operation = "update_wf_exec_log"
        log_ctx.extra = {"id": str(ctx.req.id) if ctx.req.id is not None else "", "result": result}
        self._otel.log(log_ctx)

        return result

    def get_recent_wf_exec_logs(self, ctx: WfExecLogCtx) -> int:
        logger.info("WfExecLogFacade.get_recent — limit=%d", ctx.req.limit)

        span_ctx = OtelSpanCtx()
        span_ctx.span_name = "wf_exec_log.get_recent_wf_exec_logs"
        span_ctx.service_name = SERVICE_NAME
        span_ctx.layer = "facade"
        span_ctx.aspect = ASPECT
        span_ctx.operation = "get_recent_wf_exec_logs"
        span_ctx.attributes = {"limit": ctx.req.limit}
        self._otel.start_span(span_ctx)

        result = self._fetch_recent_task.execute(ctx)

        span_ctx.result_code = result
        if result != RuntimeConstants.SUCCESS:
            span_ctx.error_message = f"get_recent_wf_exec_logs failed — result={result}"
        self._otel.end_span(span_ctx)

        metric_ctx = OtelMetricCtx()
        metric_ctx.metric_name = "wf_exec_log_queries_total"
        metric_ctx.metric_type = "counter"
        metric_ctx.value = 1
        metric_ctx.service_name = SERVICE_NAME
        metric_ctx.aspect = ASPECT
        metric_ctx.operation = "get_recent_wf_exec_logs"
        metric_ctx.labels = {"result": str(result)}
        self._otel.record_metric(metric_ctx)

        log_ctx = OtelLogCtx()
        log_ctx.level = "INFO"
        log_ctx.message = f"WfExecLogFacade.get_recent — end — limit={ctx.req.limit} result={result}"
        log_ctx.service_name = SERVICE_NAME
        log_ctx.aspect = ASPECT
        log_ctx.layer = "facade"
        log_ctx.operation = "get_recent_wf_exec_logs"
        log_ctx.extra = {"limit": ctx.req.limit, "result": result}
        self._otel.log(log_ctx)

        return result

    def get_wf_exec_log_by_id(self, ctx: WfExecLogCtx) -> int:
        logger.info("WfExecLogFacade.get_by_id — id=%s", ctx.req.id)

        span_ctx = OtelSpanCtx()
        span_ctx.span_name = "wf_exec_log.get_wf_exec_log_by_id"
        span_ctx.service_name = SERVICE_NAME
        span_ctx.layer = "facade"
        span_ctx.aspect = ASPECT
        span_ctx.operation = "get_wf_exec_log_by_id"
        span_ctx.attributes = {"id": str(ctx.req.id) if ctx.req.id is not None else ""}
        self._otel.start_span(span_ctx)

        result = self._fetch_by_id_task.execute(ctx)

        span_ctx.result_code = result
        if result != RuntimeConstants.SUCCESS:
            span_ctx.error_message = f"get_wf_exec_log_by_id failed — result={result}"
        self._otel.end_span(span_ctx)

        metric_ctx = OtelMetricCtx()
        metric_ctx.metric_name = "wf_exec_log_queries_total"
        metric_ctx.metric_type = "counter"
        metric_ctx.value = 1
        metric_ctx.service_name = SERVICE_NAME
        metric_ctx.aspect = ASPECT
        metric_ctx.operation = "get_wf_exec_log_by_id"
        metric_ctx.labels = {"result": str(result)}
        self._otel.record_metric(metric_ctx)

        log_ctx = OtelLogCtx()
        log_ctx.level = "INFO"
        log_ctx.message = f"WfExecLogFacade.get_by_id — end — id={ctx.req.id} result={result}"
        log_ctx.service_name = SERVICE_NAME
        log_ctx.aspect = ASPECT
        log_ctx.layer = "facade"
        log_ctx.operation = "get_wf_exec_log_by_id"
        log_ctx.extra = {"id": str(ctx.req.id) if ctx.req.id is not None else "", "result": result}
        self._otel.log(log_ctx)

        return result
