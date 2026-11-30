from facades.wf_exec_log.interface import WfExecLogFacade
from facades.wf_exec_log.tasks.create_wf_exec_log import CreateWfExecLogTask
from facades.wf_exec_log.tasks.update_wf_exec_log import UpdateWfExecLogTask
from facades.wf_exec_log.tasks.fetch_recent_wf_exec_logs import FetchRecentWfExecLogsTask
from facades.wf_exec_log.tasks.fetch_wf_exec_log_by_id import FetchWfExecLogByIdTask
from common.dtos.wf_exec_log_dto import WfExecLogCtx
from common.logger import get_logger

logger = get_logger("facades.wf_exec_log")


class WfExecLogFacadeImpl(WfExecLogFacade):

    def __init__(self):
        self._create_task = CreateWfExecLogTask()
        self._update_task = UpdateWfExecLogTask()
        self._fetch_recent_task = FetchRecentWfExecLogsTask()
        self._fetch_by_id_task = FetchWfExecLogByIdTask()

    def create_wf_exec_log(self, ctx: WfExecLogCtx) -> int:
        logger.info("WfExecLogFacade.create — wf_id=%s", ctx.req.wf_id)
        return self._create_task.execute(ctx)

    def update_wf_exec_log(self, ctx: WfExecLogCtx) -> int:
        logger.info("WfExecLogFacade.update — id=%s", ctx.req.id)
        return self._update_task.execute(ctx)

    def get_recent_wf_exec_logs(self, ctx: WfExecLogCtx) -> int:
        logger.info("WfExecLogFacade.get_recent — limit=%d", ctx.req.limit)
        return self._fetch_recent_task.execute(ctx)

    def get_wf_exec_log_by_id(self, ctx: WfExecLogCtx) -> int:
        logger.info("WfExecLogFacade.get_by_id — id=%s", ctx.req.id)
        return self._fetch_by_id_task.execute(ctx)
