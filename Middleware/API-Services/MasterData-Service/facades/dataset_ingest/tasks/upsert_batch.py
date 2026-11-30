from facades.dataset_ingest.tasks.interface import DatasetIngestTask
from common.dtos.dataset_ingest_dto import DatasetIngestCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger
from dao.objects_factory import DaoObjectsFactory
from dao.dataset_ingest.interface import DatasetIngestDao

logger = get_logger("tasks.upsert_batch")


class UpsertBatchTask(DatasetIngestTask):

    def __init__(self):
        self._dao: DatasetIngestDao = DaoObjectsFactory().lookup(DatasetIngestDao)

    def execute(self, ctx: DatasetIngestCtx) -> int:
        logger.info("UpsertBatchTask — start — dataset=%s rows=%d offset=%d",
                     ctx.req.dataset_name, len(ctx.req.rows), ctx.req.csv_row_offset)

        result = self._dao.upsert_batch(ctx)
        if result != RuntimeConstants.SUCCESS:
            logger.warning("UpsertBatchTask — upsert failed")
            return result

        result = self._dao.update_ingest_progress(ctx)
        if result != RuntimeConstants.SUCCESS:
            logger.warning("UpsertBatchTask — progress update failed")
            return result

        logger.info("UpsertBatchTask — end — upserted=%d total=%d",
                     ctx.batch_resp.rows_upserted, ctx.batch_resp.total_rows_imported)
        return RuntimeConstants.SUCCESS
