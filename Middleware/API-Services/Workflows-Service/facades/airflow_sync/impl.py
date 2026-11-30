from facades.airflow_sync.interface import AirflowSyncFacade
from facades.airflow_sync.tasks.get_variables import GetVariablesTask
from facades.airflow_sync.tasks.sync_variables import SyncVariablesTask
from common.dtos.airflow_sync_dto import AirflowSyncCtx
from common.logger import get_logger

logger = get_logger("facades.airflow_sync")


class AirflowSyncFacadeImpl(AirflowSyncFacade):

    def __init__(self):
        self._get_variables_task = GetVariablesTask()
        self._sync_variables_task = SyncVariablesTask()

    def get_variables(self, ctx: AirflowSyncCtx) -> int:
        logger.info("AirflowSyncFacade.get_variables")
        return self._get_variables_task.execute(ctx)

    def sync_variables(self, ctx: AirflowSyncCtx) -> int:
        logger.info("AirflowSyncFacade.sync_variables")
        return self._sync_variables_task.execute(ctx)

    def get_sync_status(self, ctx: AirflowSyncCtx) -> int:
        logger.info("AirflowSyncFacade.get_sync_status")
        from dao.objects_factory import DaoObjectsFactory
        from dao.airflow_sync.interface import AirflowSyncDao
        dao: AirflowSyncDao = DaoObjectsFactory().lookup(AirflowSyncDao)
        return dao.get_last_synced_at(ctx)
