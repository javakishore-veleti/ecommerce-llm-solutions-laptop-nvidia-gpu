from facades.workflow.tasks.interface import WorkflowTask
from common.dtos.workflow_dto import WorkflowCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger
from dao.objects_factory import DaoObjectsFactory
from dao.workflow.interface import WorkflowDao

logger = get_logger("tasks.trigger_dag")


class TriggerDagTask(WorkflowTask):

    def __init__(self):
        self._workflow_dao: WorkflowDao = DaoObjectsFactory().lookup(WorkflowDao)

    def execute(self, ctx: WorkflowCtx) -> int:
        logger.info("TriggerDagTask — start — dag_id=%s", ctx.req.dag_id)
        result = self._workflow_dao.trigger_dag(ctx)
        if result != RuntimeConstants.SUCCESS:
            logger.warning("TriggerDagTask — failed — dag_id=%s", ctx.req.dag_id)
            ctx.resp.error_message = "Failed to trigger DAG"
            return RuntimeConstants.FAILURE
        logger.info("TriggerDagTask — end — SUCCESS")
        return RuntimeConstants.SUCCESS
