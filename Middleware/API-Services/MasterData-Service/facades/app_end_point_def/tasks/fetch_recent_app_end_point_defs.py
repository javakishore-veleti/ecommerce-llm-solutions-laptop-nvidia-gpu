from facades.app_end_point_def.tasks.interface import AppEndPointDefTask
from common.dtos.app_end_point_def_dto import AppEndPointDefCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger
from dao.objects_factory import DaoObjectsFactory
from dao.app_end_point_def.interface import AppEndPointDefDao

logger = get_logger("tasks.fetch_recent_app_end_point_defs")


class FetchRecentAppEndPointDefsTask(AppEndPointDefTask):

    def __init__(self):
        self._dao: AppEndPointDefDao = DaoObjectsFactory().lookup(AppEndPointDefDao)

    def execute(self, ctx: AppEndPointDefCtx) -> int:
        logger.info("FetchRecentAppEndPointDefsTask — start — limit=%d", ctx.req.limit)
        result = self._dao.find_recent_app_end_point_defs(ctx)
        if result != RuntimeConstants.SUCCESS:
            logger.warning("FetchRecentAppEndPointDefsTask — failed")
            return result
        logger.info("FetchRecentAppEndPointDefsTask — end — count=%d", len(ctx.list_resp.endpoints))
        return RuntimeConstants.SUCCESS
