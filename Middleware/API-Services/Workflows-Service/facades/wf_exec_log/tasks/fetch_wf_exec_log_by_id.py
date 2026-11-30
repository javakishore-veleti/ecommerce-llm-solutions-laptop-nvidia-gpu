from facades.wf_exec_log.tasks.interface import WfExecLogTask
from common.dtos.wf_exec_log_dto import WfExecLogCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger
from dao.objects_factory import DaoObjectsFactory
from dao.wf_exec_log.interface import WfExecLogDao

logger = get_logger("tasks.fetch_wf_exec_log_by_id")


class FetchWfExecLogByIdTask(WfExecLogTask):

    def __init__(self):
        self._dao: WfExecLogDao = DaoObjectsFactory().lookup(WfExecLogDao)

    def execute(self, ctx: WfExecLogCtx) -> int:
        logger.info("FetchWfExecLogByIdTask — start — id=%s", ctx.req.id)
        result = self._dao.find_wf_exec_log_by_id(ctx)
        if result != RuntimeConstants.SUCCESS:
            logger.warning("FetchWfExecLogByIdTask — failed")
            return result
        logger.info("FetchWfExecLogByIdTask — end — SUCCESS")
        return RuntimeConstants.SUCCESS
