from abc import ABC, abstractmethod
from common.dtos.dataset_dto import DatasetCtx


class DatasetFacade(ABC):

    @abstractmethod
    def get_datasets_by_category(self, ctx: DatasetCtx) -> int:
        pass

    @abstractmethod
    def get_dataset_by_name(self, ctx: DatasetCtx) -> int:
        pass

    @abstractmethod
    def update_phase_status(self, ctx: DatasetCtx) -> int:
        pass
