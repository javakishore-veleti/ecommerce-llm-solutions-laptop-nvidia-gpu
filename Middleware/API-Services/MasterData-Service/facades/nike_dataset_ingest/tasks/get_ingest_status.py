from facades.nike_dataset_ingest.tasks.interface import NikeDatasetIngestTask
from common.dtos.nike_dataset_ingest_dto import NikeDatasetIngestCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger
from dao.objects_factory import DaoObjectsFactory
from dao.nike_dataset_ingest.interface import NikeDatasetIngestDao

logger = get_logger("tasks.get_ingest_status")


class GetIngestStatusTask(NikeDatasetIngestTask):

    def __init__(self):
        self._dao: NikeDatasetIngestDao = DaoObjectsFactory().lookup(NikeDatasetIngestDao)

    def execute(self, ctx: NikeDatasetIngestCtx) -> int:
        logger.info("GetIngestStatusTask — start")
        result = self._dao.get_ingest_status(ctx)
        if result != RuntimeConstants.SUCCESS:
            logger.warning("GetIngestStatusTask — failed")
            return result
        logger.info("GetIngestStatusTask — end — status=%s", ctx.status_resp.status)
        return RuntimeConstants.SUCCESS
