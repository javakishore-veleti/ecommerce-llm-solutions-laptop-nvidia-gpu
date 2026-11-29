from facades.wf_exec_log.tasks.interface import WfExecLogTask
from common.dtos.wf_exec_log_dto import WfExecLogCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger
from dao.objects_factory import DaoObjectsFactory
from dao.wf_exec_log.interface import WfExecLogDao

logger = get_logger("tasks.fetch_recent_wf_exec_logs")


class FetchRecentWfExecLogsTask(WfExecLogTask):

    def __init__(self):
        self._dao: WfExecLogDao = DaoObjectsFactory().lookup(WfExecLogDao)

    def execute(self, ctx: WfExecLogCtx) -> int:
        logger.info("FetchRecentWfExecLogsTask — start — limit=%d", ctx.req.limit)
        result = self._dao.find_recent_wf_exec_logs(ctx)
        if result != RuntimeConstants.SUCCESS:
            logger.warning("FetchRecentWfExecLogsTask — failed")
            ctx.list_resp.error_message = "Failed to fetch wf_exec_log entries"
            return RuntimeConstants.FAILURE
        logger.info("FetchRecentWfExecLogsTask — end — SUCCESS")
        return RuntimeConstants.SUCCESS
