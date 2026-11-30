from abc import ABC, abstractmethod
from common.dtos.dataset_ingest_dto import DatasetIngestCtx


class DatasetIngestTask(ABC):

    @abstractmethod
    def execute(self, ctx: DatasetIngestCtx) -> int:
        pass
