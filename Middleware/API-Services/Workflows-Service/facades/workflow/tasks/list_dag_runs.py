from facades.workflow.tasks.interface import WorkflowTask
from common.dtos.workflow_dto import WorkflowCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger
from dao.objects_factory import DaoObjectsFactory
from dao.workflow.interface import WorkflowDao

logger = get_logger("tasks.list_dag_runs")


class ListDagRunsTask(WorkflowTask):

    def __init__(self):
        self._workflow_dao: WorkflowDao = DaoObjectsFactory().lookup(WorkflowDao)

    def execute(self, ctx: WorkflowCtx) -> int:
        logger.info("ListDagRunsTask — start — dag_id=%s", ctx.req.dag_id)
        result = self._workflow_dao.list_dag_runs(ctx)
        if result != RuntimeConstants.SUCCESS:
            logger.warning("ListDagRunsTask — failed — dag_id=%s", ctx.req.dag_id)
            ctx.list_resp.error_message = "Failed to list DAG runs"
            return RuntimeConstants.FAILURE
        logger.info("ListDagRunsTask — end — SUCCESS — count=%d", len(ctx.list_resp.workflows))
        return RuntimeConstants.SUCCESS
