from abc import ABC, abstractmethod
from common.dtos.dataset_dto import DatasetCtx


class DatasetDao(ABC):

    @abstractmethod
    def find_by_category(self, ctx: DatasetCtx) -> int:
        pass

    @abstractmethod
    def find_by_name(self, ctx: DatasetCtx) -> int:
        pass

    @abstractmethod
    def update_phase_status(self, ctx: DatasetCtx) -> int:
        pass
