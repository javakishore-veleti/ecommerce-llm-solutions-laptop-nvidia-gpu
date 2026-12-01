from facades.dataset.interface import DatasetFacade
from common.dtos.dataset_dto import DatasetCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger
from dao.objects_factory import DaoObjectsFactory
from dao.dataset.interface import DatasetDao

logger = get_logger("facades.dataset")


class DatasetFacadeImpl(DatasetFacade):

    def __init__(self):
        self._dao: DatasetDao = DaoObjectsFactory().lookup(DatasetDao)

    def get_datasets_by_category(self, ctx: DatasetCtx) -> int:
        logger.info("DatasetFacade.get_datasets_by_category — category=%s", ctx.category)
        result = self._dao.find_by_category(ctx)
        logger.info("DatasetFacade.get_datasets_by_category — end — result=%d", result)
        return result

    def get_dataset_by_name(self, ctx: DatasetCtx) -> int:
        logger.info("DatasetFacade.get_dataset_by_name — name=%s", ctx.name)
        result = self._dao.find_by_name(ctx)
        logger.info("DatasetFacade.get_dataset_by_name — end — result=%d", result)
        return result

    def update_phase_status(self, ctx: DatasetCtx) -> int:
        logger.info("DatasetFacade.update_phase_status — name=%s", ctx.name)
        result = self._dao.update_phase_status(ctx)
        logger.info("DatasetFacade.update_phase_status — end — result=%d", result)
        return result
