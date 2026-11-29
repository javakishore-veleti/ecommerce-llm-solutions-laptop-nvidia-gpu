from abc import ABC, abstractmethod
from common.dtos.airflow_sync_dto import AirflowSyncCtx


class AirflowSyncTask(ABC):

    @abstractmethod
    def execute(self, ctx: AirflowSyncCtx) -> int:
        pass
