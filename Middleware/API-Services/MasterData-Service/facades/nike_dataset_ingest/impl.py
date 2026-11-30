from facades.nike_dataset_ingest.interface import NikeDatasetIngestFacade
from facades.nike_dataset_ingest.tasks.upsert_batch import UpsertBatchTask
from facades.nike_dataset_ingest.tasks.get_ingest_status import GetIngestStatusTask
from common.dtos.nike_dataset_ingest_dto import NikeDatasetIngestCtx
from common.logger import get_logger

logger = get_logger("facades.nike_dataset_ingest")


class NikeDatasetIngestFacadeImpl(NikeDatasetIngestFacade):

    def __init__(self):
        self._upsert_batch_task = UpsertBatchTask()
        self._get_ingest_status_task = GetIngestStatusTask()

    def ingest_batch(self, ctx: NikeDatasetIngestCtx) -> int:
        logger.info("NikeDatasetIngestFacade.ingest_batch — rows=%d", len(ctx.req.rows))
        return self._upsert_batch_task.execute(ctx)

    def get_ingest_status(self, ctx: NikeDatasetIngestCtx) -> int:
        logger.info("NikeDatasetIngestFacade.get_ingest_status")
        return self._get_ingest_status_task.execute(ctx)
