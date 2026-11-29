from facades.settings.tasks.interface import SettingsTask
from common.dtos.settings_dto import SettingsCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger
from dao.objects_factory import DaoObjectsFactory
from dao.settings.interface import SettingsDao

logger = get_logger("tasks.fetch_settings_detail")


class FetchSettingsDetailTask(SettingsTask):

    def __init__(self):
        self._settings_dao: SettingsDao = DaoObjectsFactory().lookup(SettingsDao)

    def execute(self, ctx: SettingsCtx) -> int:
        logger.info("FetchSettingsDetailTask — start — id=%s", ctx.req.id)
        result = self._settings_dao.find_settings_by_id(ctx)
        if result != RuntimeConstants.SUCCESS:
            logger.warning("FetchSettingsDetailTask — DAO returned %d", result)
            ctx.resp.error_message = "Settings entry not found"
            return RuntimeConstants.FAILURE
        logger.info("FetchSettingsDetailTask — end — SUCCESS")
        return RuntimeConstants.SUCCESS
