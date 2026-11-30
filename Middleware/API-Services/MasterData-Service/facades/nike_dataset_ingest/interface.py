from abc import ABC, abstractmethod
from common.dtos.nike_dataset_ingest_dto import NikeDatasetIngestCtx


class NikeDatasetIngestFacade(ABC):

    @abstractmethod
    def ingest_batch(self, ctx: NikeDatasetIngestCtx) -> int:
        pass

    @abstractmethod
    def get_ingest_status(self, ctx: NikeDatasetIngestCtx) -> int:
        pass
