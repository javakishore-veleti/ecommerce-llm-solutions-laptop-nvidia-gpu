from abc import ABC, abstractmethod
from common.dtos.dataset_ingest_dto import DatasetIngestCtx


class DatasetIngestDao(ABC):

    @abstractmethod
    def upsert_batch(self, ctx: DatasetIngestCtx) -> int:
        pass

    @abstractmethod
    def get_ingest_status(self, ctx: DatasetIngestCtx) -> int:
        pass

    @abstractmethod
    def update_ingest_progress(self, ctx: DatasetIngestCtx) -> int:
        pass
