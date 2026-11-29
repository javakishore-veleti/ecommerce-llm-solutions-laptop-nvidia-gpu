from facades.settings.interface import SettingsFacade
from facades.settings.tasks.fetch_recent_settings import FetchRecentSettingsTask
from facades.settings.tasks.fetch_settings_detail import FetchSettingsDetailTask
from facades.settings.tasks.create_settings import CreateSettingsTask
from facades.settings.tasks.fetch_purposes import FetchPurposesTask
from common.dtos.settings_dto import SettingsCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger

logger = get_logger("facades.settings")


class SettingsFacadeImpl(SettingsFacade):

    def __init__(self):
        self._fetch_recent_task = FetchRecentSettingsTask()
        self._fetch_detail_task = FetchSettingsDetailTask()
        self._create_task = CreateSettingsTask()
        self._fetch_purposes_task = FetchPurposesTask()

    def get_recent_settings(self, ctx: SettingsCtx) -> int:
        logger.info("SettingsFacade.get_recent_settings — start")

        result = self._fetch_purposes_task.execute(ctx)
        if result != RuntimeConstants.SUCCESS:
            return result

        result = self._fetch_recent_task.execute(ctx)
        logger.info("SettingsFacade.get_recent_settings — end — result=%d", result)
        return result

    def get_settings_by_id(self, ctx: SettingsCtx) -> int:
        logger.info("SettingsFacade.get_settings_by_id — start — id=%s", ctx.req.id)
        result = self._fetch_detail_task.execute(ctx)
        logger.info("SettingsFacade.get_settings_by_id — end — result=%d", result)
        return result

    def create_settings(self, ctx: SettingsCtx) -> int:
        logger.info("SettingsFacade.create_settings — start — purpose=%s", ctx.req.purpose)
        result = self._create_task.execute(ctx)
        logger.info("SettingsFacade.create_settings — end — result=%d", result)
        return result
