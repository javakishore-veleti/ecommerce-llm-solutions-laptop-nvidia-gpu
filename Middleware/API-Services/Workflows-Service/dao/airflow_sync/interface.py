from abc import ABC, abstractmethod
from common.dtos.airflow_sync_dto import AirflowSyncCtx


class AirflowSyncDao(ABC):

    @abstractmethod
    def get_last_synced_at(self, ctx: AirflowSyncCtx) -> int:
        pass

    @abstractmethod
    def record_sync(self, ctx: AirflowSyncCtx) -> int:
        pass
