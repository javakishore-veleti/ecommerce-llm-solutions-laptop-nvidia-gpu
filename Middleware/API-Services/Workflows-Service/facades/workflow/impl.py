from facades.workflow.interface import WorkflowFacade
from facades.workflow.tasks.trigger_dag import TriggerDagTask
from facades.workflow.tasks.get_dag_status import GetDagStatusTask
from facades.workflow.tasks.list_dag_runs import ListDagRunsTask
from common.dtos.workflow_dto import WorkflowCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger
from common.otel.otel_factory import OtelFactory
from common.otel.otel_dtos import OtelSpanCtx, OtelMetricCtx, OtelLogCtx

logger = get_logger("facades.workflow")

SERVICE_NAME = "Workflows-Service"
ASPECT = "workflow"


class WorkflowFacadeImpl(WorkflowFacade):

    def __init__(self):
        self._trigger_dag_task = TriggerDagTask()
        self._get_dag_status_task = GetDagStatusTask()
        self._list_dag_runs_task = ListDagRunsTask()
        self._otel = OtelFactory().lookup()

    def trigger_workflow(self, ctx: WorkflowCtx) -> int:
        logger.info("WorkflowFacade.trigger_workflow — start — dag_id=%s", ctx.req.dag_id)

        span_ctx = OtelSpanCtx()
        span_ctx.span_name = "workflow.trigger_workflow"
        span_ctx.service_name = SERVICE_NAME
        span_ctx.layer = "facade"
        span_ctx.aspect = ASPECT
        span_ctx.operation = "trigger_workflow"
        span_ctx.attributes = {"dag_id": ctx.req.dag_id or ""}
        self._otel.start_span(span_ctx)

        result = self._trigger_dag_task.execute(ctx)

        span_ctx.result_code = result
        if result != RuntimeConstants.SUCCESS:
            span_ctx.error_message = f"trigger_workflow failed — result={result}"
        self._otel.end_span(span_ctx)

        metric_ctx = OtelMetricCtx()
        metric_ctx.metric_name = "workflow_trigger_total"
        metric_ctx.metric_type = "counter"
        metric_ctx.value = 1
        metric_ctx.service_name = SERVICE_NAME
        metric_ctx.aspect = ASPECT
        metric_ctx.operation = "trigger_workflow"
        metric_ctx.labels = {"result": str(result)}
        self._otel.record_metric(metric_ctx)

        log_ctx = OtelLogCtx()
        log_ctx.level = "INFO"
        log_ctx.message = f"WorkflowFacade.trigger_workflow — end — dag_id={ctx.req.dag_id} result={result}"
        log_ctx.service_name = SERVICE_NAME
        log_ctx.aspect = ASPECT
        log_ctx.layer = "facade"
        log_ctx.operation = "trigger_workflow"
        log_ctx.extra = {"dag_id": ctx.req.dag_id or "", "result": result}
        self._otel.log(log_ctx)

        logger.info("WorkflowFacade.trigger_workflow — end — result=%d", result)
        return result

    def get_workflow_status(self, ctx: WorkflowCtx) -> int:
        logger.info("WorkflowFacade.get_workflow_status — start — dag_id=%s", ctx.req.dag_id)

        span_ctx = OtelSpanCtx()
        span_ctx.span_name = "workflow.get_workflow_status"
        span_ctx.service_name = SERVICE_NAME
        span_ctx.layer = "facade"
        span_ctx.aspect = ASPECT
        span_ctx.operation = "get_workflow_status"
        span_ctx.attributes = {"dag_id": ctx.req.dag_id or ""}
        self._otel.start_span(span_ctx)

        result = self._get_dag_status_task.execute(ctx)

        span_ctx.result_code = result
        if result != RuntimeConstants.SUCCESS:
            span_ctx.error_message = f"get_workflow_status failed — result={result}"
        self._otel.end_span(span_ctx)

        metric_ctx = OtelMetricCtx()
        metric_ctx.metric_name = "workflow_trigger_total"
        metric_ctx.metric_type = "counter"
        metric_ctx.value = 1
        metric_ctx.service_name = SERVICE_NAME
        metric_ctx.aspect = ASPECT
        metric_ctx.operation = "get_workflow_status"
        metric_ctx.labels = {"result": str(result)}
        self._otel.record_metric(metric_ctx)

        log_ctx = OtelLogCtx()
        log_ctx.level = "INFO"
        log_ctx.message = f"WorkflowFacade.get_workflow_status — end — dag_id={ctx.req.dag_id} result={result}"
        log_ctx.service_name = SERVICE_NAME
        log_ctx.aspect = ASPECT
        log_ctx.layer = "facade"
        log_ctx.operation = "get_workflow_status"
        log_ctx.extra = {"dag_id": ctx.req.dag_id or "", "result": result}
        self._otel.log(log_ctx)

        logger.info("WorkflowFacade.get_workflow_status — end — result=%d", result)
        return result

    def list_workflows(self, ctx: WorkflowCtx) -> int:
        logger.info("WorkflowFacade.list_workflows — start — dag_id=%s", ctx.req.dag_id)

        span_ctx = OtelSpanCtx()
        span_ctx.span_name = "workflow.list_workflows"
        span_ctx.service_name = SERVICE_NAME
        span_ctx.layer = "facade"
        span_ctx.aspect = ASPECT
        span_ctx.operation = "list_workflows"
        span_ctx.attributes = {}
        self._otel.start_span(span_ctx)

        result = self._list_dag_runs_task.execute(ctx)

        span_ctx.result_code = result
        self._otel.end_span(span_ctx)

        metric_ctx = OtelMetricCtx()
        metric_ctx.metric_name = "workflow_trigger_total"
        metric_ctx.metric_type = "counter"
        metric_ctx.value = 1
        metric_ctx.service_name = SERVICE_NAME
        metric_ctx.aspect = ASPECT
        metric_ctx.operation = "list_workflows"
        metric_ctx.labels = {"result": str(result)}
        self._otel.record_metric(metric_ctx)

        log_ctx = OtelLogCtx()
        log_ctx.level = "INFO"
        log_ctx.message = f"WorkflowFacade.list_workflows — end — result={result}"
        log_ctx.service_name = SERVICE_NAME
        log_ctx.aspect = ASPECT
        log_ctx.layer = "facade"
        log_ctx.operation = "list_workflows"
        log_ctx.extra = {"result": result}
        self._otel.log(log_ctx)

        return result
