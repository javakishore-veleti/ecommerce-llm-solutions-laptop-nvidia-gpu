from facades.workflow.tasks.interface import WorkflowTask
from common.dtos.workflow_dto import WorkflowCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger
from dao.objects_factory import DaoObjectsFactory
from dao.workflow.interface import WorkflowDao

logger = get_logger("tasks.get_dag_status")


class GetDagStatusTask(WorkflowTask):

    def __init__(self):
        self._workflow_dao: WorkflowDao = DaoObjectsFactory().lookup(WorkflowDao)

    def execute(self, ctx: WorkflowCtx) -> int:
        logger.info("GetDagStatusTask — start — dag_id=%s run_id=%s", ctx.req.dag_id, ctx.req.dag_run_id)
        result = self._workflow_dao.get_dag_run_status(ctx)
        if result != RuntimeConstants.SUCCESS:
            logger.warning("GetDagStatusTask — failed — dag_id=%s", ctx.req.dag_id)
            ctx.resp.error_message = "Failed to get DAG run status"
            return RuntimeConstants.FAILURE
        logger.info("GetDagStatusTask — end — SUCCESS")
        return RuntimeConstants.SUCCESS
