from abc import ABC, abstractmethod
from common.dtos.dataset_ingest_dto import DatasetIngestCtx


class DatasetIngestFacade(ABC):

    @abstractmethod
    def ingest_batch(self, ctx: DatasetIngestCtx) -> int:
        pass

    @abstractmethod
    def get_ingest_status(self, ctx: DatasetIngestCtx) -> int:
        pass
