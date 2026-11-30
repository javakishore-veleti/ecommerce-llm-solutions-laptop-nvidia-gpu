from facades.app_end_point_def.interface import AppEndPointDefFacade
from facades.app_end_point_def.tasks.fetch_recent_app_end_point_defs import FetchRecentAppEndPointDefsTask
from facades.app_end_point_def.tasks.fetch_app_end_point_def_by_id import FetchAppEndPointDefByIdTask
from facades.app_end_point_def.tasks.create_app_end_point_def import CreateAppEndPointDefTask
from common.dtos.app_end_point_def_dto import AppEndPointDefCtx
from common.logger import get_logger

logger = get_logger("facades.app_end_point_def")


class AppEndPointDefFacadeImpl(AppEndPointDefFacade):

    def __init__(self):
        self._fetch_recent_task = FetchRecentAppEndPointDefsTask()
        self._fetch_by_id_task = FetchAppEndPointDefByIdTask()
        self._create_task = CreateAppEndPointDefTask()

    def get_recent_app_end_point_defs(self, ctx: AppEndPointDefCtx) -> int:
        logger.info("AppEndPointDefFacade.get_recent — limit=%d", ctx.req.limit)
        return self._fetch_recent_task.execute(ctx)

    def get_app_end_point_def_by_id(self, ctx: AppEndPointDefCtx) -> int:
        logger.info("AppEndPointDefFacade.get_by_id — id=%s", ctx.req.id)
        return self._fetch_by_id_task.execute(ctx)

    def create_app_end_point_def(self, ctx: AppEndPointDefCtx) -> int:
        logger.info("AppEndPointDefFacade.create — name=%s", ctx.req.name)
        return self._create_task.execute(ctx)
