from facades.app_end_point_def.tasks.interface import AppEndPointDefTask
from common.dtos.app_end_point_def_dto import AppEndPointDefCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger
from dao.objects_factory import DaoObjectsFactory
from dao.app_end_point_def.interface import AppEndPointDefDao

logger = get_logger("tasks.fetch_app_end_point_def_by_id")


class FetchAppEndPointDefByIdTask(AppEndPointDefTask):

    def __init__(self):
        self._dao: AppEndPointDefDao = DaoObjectsFactory().lookup(AppEndPointDefDao)

    def execute(self, ctx: AppEndPointDefCtx) -> int:
        logger.info("FetchAppEndPointDefByIdTask — start — id=%s", ctx.req.id)
        result = self._dao.find_app_end_point_def_by_id(ctx)
        if result != RuntimeConstants.SUCCESS:
            logger.warning("FetchAppEndPointDefByIdTask — failed")
            return result
        logger.info("FetchAppEndPointDefByIdTask — end — SUCCESS")
        return RuntimeConstants.SUCCESS
