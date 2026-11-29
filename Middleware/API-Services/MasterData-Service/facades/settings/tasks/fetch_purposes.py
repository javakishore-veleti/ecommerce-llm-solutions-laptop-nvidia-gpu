from facades.settings.tasks.interface import SettingsTask
from common.dtos.settings_dto import SettingsCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger
from dao.objects_factory import DaoObjectsFactory
from dao.settings.interface import SettingsDao

logger = get_logger("tasks.fetch_purposes")


class FetchPurposesTask(SettingsTask):

    def __init__(self):
        self._settings_dao: SettingsDao = DaoObjectsFactory().lookup(SettingsDao)

    def execute(self, ctx: SettingsCtx) -> int:
        logger.info("FetchPurposesTask — start")
        result = self._settings_dao.find_distinct_purposes(ctx)
        if result != RuntimeConstants.SUCCESS:
            logger.warning("FetchPurposesTask — DAO returned %d", result)
            return RuntimeConstants.FAILURE
        logger.info("FetchPurposesTask — end — SUCCESS")
        return RuntimeConstants.SUCCESS
