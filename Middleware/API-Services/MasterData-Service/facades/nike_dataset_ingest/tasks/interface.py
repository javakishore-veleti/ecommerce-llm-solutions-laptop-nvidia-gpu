from abc import ABC, abstractmethod
from common.dtos.nike_dataset_ingest_dto import NikeDatasetIngestCtx


class NikeDatasetIngestTask(ABC):

    @abstractmethod
    def execute(self, ctx: NikeDatasetIngestCtx) -> int:
        pass
