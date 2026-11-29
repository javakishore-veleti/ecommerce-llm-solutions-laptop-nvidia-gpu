from facades.settings.tasks.interface import SettingsTask
from common.dtos.settings_dto import SettingsCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger
from dao.objects_factory import DaoObjectsFactory
from dao.settings.interface import SettingsDao

logger = get_logger("tasks.fetch_recent_settings")


class FetchRecentSettingsTask(SettingsTask):

    def __init__(self):
        self._settings_dao: SettingsDao = DaoObjectsFactory().lookup(SettingsDao)

    def execute(self, ctx: SettingsCtx) -> int:
        logger.info("FetchRecentSettingsTask — start")
        result = self._settings_dao.find_recent_settings(ctx)
        if result != RuntimeConstants.SUCCESS:
            logger.warning("FetchRecentSettingsTask — DAO returned %d", result)
            ctx.list_resp.error_message = "Failed to fetch settings"
            return RuntimeConstants.FAILURE
        logger.info("FetchRecentSettingsTask — end — SUCCESS")
        return RuntimeConstants.SUCCESS
