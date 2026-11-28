from facades.workflow.interface import WorkflowFacade
from facades.workflow.tasks.trigger_dag import TriggerDagTask
from facades.workflow.tasks.get_dag_status import GetDagStatusTask
from common.dtos.workflow_dto import WorkflowCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger

logger = get_logger("facades.workflow")


class WorkflowFacadeImpl(WorkflowFacade):

    def __init__(self):
        self._trigger_dag_task = TriggerDagTask()
        self._get_dag_status_task = GetDagStatusTask()

    def trigger_workflow(self, ctx: WorkflowCtx) -> int:
        logger.info("WorkflowFacade.trigger_workflow — start — dag_id=%s", ctx.req.dag_id)
        result = self._trigger_dag_task.execute(ctx)
        logger.info("WorkflowFacade.trigger_workflow — end — result=%d", result)
        return result

    def get_workflow_status(self, ctx: WorkflowCtx) -> int:
        logger.info("WorkflowFacade.get_workflow_status — start — dag_id=%s", ctx.req.dag_id)
        result = self._get_dag_status_task.execute(ctx)
        logger.info("WorkflowFacade.get_workflow_status — end — result=%d", result)
        return result

    def list_workflows(self, ctx: WorkflowCtx) -> int:
        logger.info("WorkflowFacade.list_workflows — start — dag_id=%s", ctx.req.dag_id)
        # TODO: implement list DAG runs task
        return RuntimeConstants.SUCCESS
