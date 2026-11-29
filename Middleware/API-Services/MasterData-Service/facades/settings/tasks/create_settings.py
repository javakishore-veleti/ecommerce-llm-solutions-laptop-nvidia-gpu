from facades.settings.tasks.interface import SettingsTask
from common.dtos.settings_dto import SettingsCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger
from dao.objects_factory import DaoObjectsFactory
from dao.settings.interface import SettingsDao

logger = get_logger("tasks.create_settings")


class CreateSettingsTask(SettingsTask):

    def __init__(self):
        self._settings_dao: SettingsDao = DaoObjectsFactory().lookup(SettingsDao)

    def execute(self, ctx: SettingsCtx) -> int:
        logger.info("CreateSettingsTask — start — purpose=%s", ctx.req.purpose)
        result = self._settings_dao.create_settings(ctx)
        if result != RuntimeConstants.SUCCESS:
            logger.warning("CreateSettingsTask — DAO returned %d", result)
            ctx.resp.error_message = "Failed to create settings entry"
            return RuntimeConstants.FAILURE
        logger.info("CreateSettingsTask — end — SUCCESS")
        return RuntimeConstants.SUCCESS
