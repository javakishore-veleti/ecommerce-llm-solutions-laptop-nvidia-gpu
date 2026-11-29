from facades.wf_exec_log.tasks.interface import WfExecLogTask
from common.dtos.wf_exec_log_dto import WfExecLogCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger
from dao.objects_factory import DaoObjectsFactory
from dao.wf_exec_log.interface import WfExecLogDao

logger = get_logger("tasks.create_wf_exec_log")


class CreateWfExecLogTask(WfExecLogTask):

    def __init__(self):
        self._dao: WfExecLogDao = DaoObjectsFactory().lookup(WfExecLogDao)

    def execute(self, ctx: WfExecLogCtx) -> int:
        logger.info("CreateWfExecLogTask — start — wf_id=%s", ctx.req.wf_id)
        result = self._dao.create_wf_exec_log(ctx)
        if result != RuntimeConstants.SUCCESS:
            logger.warning("CreateWfExecLogTask — failed")
            ctx.resp.error_message = "Failed to create wf_exec_log entry"
            return RuntimeConstants.FAILURE
        logger.info("CreateWfExecLogTask — end — SUCCESS")
        return RuntimeConstants.SUCCESS
