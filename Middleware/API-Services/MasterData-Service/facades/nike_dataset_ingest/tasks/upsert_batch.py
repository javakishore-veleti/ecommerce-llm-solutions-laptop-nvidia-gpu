from facades.nike_dataset_ingest.tasks.interface import NikeDatasetIngestTask
from common.dtos.nike_dataset_ingest_dto import NikeDatasetIngestCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger
from dao.objects_factory import DaoObjectsFactory
from dao.nike_dataset_ingest.interface import NikeDatasetIngestDao

logger = get_logger("tasks.upsert_batch")


class UpsertBatchTask(NikeDatasetIngestTask):

    def __init__(self):
        self._dao: NikeDatasetIngestDao = DaoObjectsFactory().lookup(NikeDatasetIngestDao)

    def execute(self, ctx: NikeDatasetIngestCtx) -> int:
        logger.info("UpsertBatchTask — start — rows=%d offset=%d", len(ctx.req.rows), ctx.req.csv_row_offset)

        # Step 1: UPSERT rows into nike_products_66k.sizes
        result = self._dao.upsert_batch(ctx)
        if result != RuntimeConstants.SUCCESS:
            logger.warning("UpsertBatchTask — upsert failed")
            return result

        # Step 2: Update ingest progress in app_end_point_def
        result = self._dao.update_ingest_progress(ctx)
        if result != RuntimeConstants.SUCCESS:
            logger.warning("UpsertBatchTask — progress update failed")
            return result

        logger.info("UpsertBatchTask — end — upserted=%d total=%d",
                     ctx.batch_resp.rows_upserted, ctx.batch_resp.total_rows_imported)
        return RuntimeConstants.SUCCESS
