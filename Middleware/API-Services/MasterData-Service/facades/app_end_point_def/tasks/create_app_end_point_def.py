from facades.app_end_point_def.tasks.interface import AppEndPointDefTask
from common.dtos.app_end_point_def_dto import AppEndPointDefCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger
from dao.objects_factory import DaoObjectsFactory
from dao.app_end_point_def.interface import AppEndPointDefDao

logger = get_logger("tasks.create_app_end_point_def")


class CreateAppEndPointDefTask(AppEndPointDefTask):

    def __init__(self):
        self._dao: AppEndPointDefDao = DaoObjectsFactory().lookup(AppEndPointDefDao)

    def execute(self, ctx: AppEndPointDefCtx) -> int:
        logger.info("CreateAppEndPointDefTask — start — name=%s", ctx.req.name)
        result = self._dao.create_app_end_point_def(ctx)
        if result != RuntimeConstants.SUCCESS:
            logger.warning("CreateAppEndPointDefTask — failed")
            return result
        logger.info("CreateAppEndPointDefTask — end — id=%s", ctx.resp.id)
        return RuntimeConstants.SUCCESS
