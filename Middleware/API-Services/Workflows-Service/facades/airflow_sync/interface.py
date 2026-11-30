from abc import ABC, abstractmethod
from common.dtos.airflow_sync_dto import AirflowSyncCtx


class AirflowSyncFacade(ABC):

    @abstractmethod
    def get_variables(self, ctx: AirflowSyncCtx) -> int:
        pass

    @abstractmethod
    def sync_variables(self, ctx: AirflowSyncCtx) -> int:
        pass

    @abstractmethod
    def get_sync_status(self, ctx: AirflowSyncCtx) -> int:
        pass
