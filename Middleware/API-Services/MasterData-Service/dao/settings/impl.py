from dao.settings.interface import SettingsDao
from common.dtos.settings_dto import SettingsCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger

logger = get_logger("dao.settings")


class SettingsDaoImpl(SettingsDao):

    def find_recent_settings(self, ctx: SettingsCtx) -> int:
        logger.info("SettingsDao.find_recent_settings — limit=%d", ctx.req.limit)
        # TODO: query settings table with filters, ORDER BY created_on DESC LIMIT ctx.req.limit
        return RuntimeConstants.SUCCESS

    def find_settings_by_id(self, ctx: SettingsCtx) -> int:
        logger.info("SettingsDao.find_settings_by_id — id=%s", ctx.req.id)
        # TODO: query settings table by id
        return RuntimeConstants.SUCCESS

    def create_settings(self, ctx: SettingsCtx) -> int:
        logger.info("SettingsDao.create_settings — purpose=%s", ctx.req.purpose)
        # TODO: INSERT INTO settings (id, purpose, source, target, optional_fields, status, latest_status, latest_status_dt, first_status_dt, created_on, updated_on, created_by, updated_by)
        return RuntimeConstants.SUCCESS

    def find_distinct_purposes(self, ctx: SettingsCtx) -> int:
        logger.info("SettingsDao.find_distinct_purposes")
        # TODO: SELECT DISTINCT purpose FROM settings ORDER BY purpose
        return RuntimeConstants.SUCCESS
