from facades.dataset_ingest.tasks.interface import DatasetIngestTask
from common.dtos.dataset_ingest_dto import DatasetIngestCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger
from dao.objects_factory import DaoObjectsFactory
from dao.dataset_ingest.interface import DatasetIngestDao

logger = get_logger("tasks.get_ingest_status")


class GetIngestStatusTask(DatasetIngestTask):

    def __init__(self):
        self._dao: DatasetIngestDao = DaoObjectsFactory().lookup(DatasetIngestDao)

    def execute(self, ctx: DatasetIngestCtx) -> int:
        logger.info("GetIngestStatusTask — start — dataset=%s",
                     ctx.req.dataset_name if ctx.req else "unknown")
        result = self._dao.get_ingest_status(ctx)
        if result != RuntimeConstants.SUCCESS:
            logger.warning("GetIngestStatusTask — failed")
            return result
        logger.info("GetIngestStatusTask — end — status=%s", ctx.status_resp.status)
        return RuntimeConstants.SUCCESS
