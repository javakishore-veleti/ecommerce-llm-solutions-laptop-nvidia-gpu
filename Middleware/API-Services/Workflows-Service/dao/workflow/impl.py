from dao.workflow.interface import WorkflowDao
from common.dtos.workflow_dto import WorkflowCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger

logger = get_logger("dao.workflow")


class WorkflowDaoImpl(WorkflowDao):

    def trigger_dag(self, ctx: WorkflowCtx) -> int:
        logger.info("WorkflowDao.trigger_dag — dag_id=%s", ctx.req.dag_id)
        # TODO: call Airflow REST API to trigger DAG
        return RuntimeConstants.SUCCESS

    def get_dag_run_status(self, ctx: WorkflowCtx) -> int:
        logger.info("WorkflowDao.get_dag_run_status — dag_id=%s run_id=%s", ctx.req.dag_id, ctx.req.dag_run_id)
        # TODO: call Airflow REST API to get DAG run status
        return RuntimeConstants.SUCCESS

    def list_dag_runs(self, ctx: WorkflowCtx) -> int:
        logger.info("WorkflowDao.list_dag_runs — dag_id=%s", ctx.req.dag_id)
        # TODO: call Airflow REST API to list DAG runs
        return RuntimeConstants.SUCCESS
