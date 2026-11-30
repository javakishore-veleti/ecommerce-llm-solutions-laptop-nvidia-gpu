from abc import ABC, abstractmethod
from common.dtos.nike_dataset_ingest_dto import NikeDatasetIngestCtx


class NikeDatasetIngestDao(ABC):

    @abstractmethod
    def upsert_batch(self, ctx: NikeDatasetIngestCtx) -> int:
        pass

    @abstractmethod
    def get_ingest_status(self, ctx: NikeDatasetIngestCtx) -> int:
        pass

    @abstractmethod
    def update_ingest_progress(self, ctx: NikeDatasetIngestCtx) -> int:
        pass
