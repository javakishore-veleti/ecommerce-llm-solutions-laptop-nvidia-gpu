from dao.wf_exec_log.interface import WfExecLogDao
from common.dtos.wf_exec_log_dto import WfExecLogCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger

logger = get_logger("dao.wf_exec_log")


class WfExecLogDaoImpl(WfExecLogDao):

    def create_wf_exec_log(self, ctx: WfExecLogCtx) -> int:
        logger.info("WfExecLogDao.create — wf_id=%s engine=%s", ctx.req.wf_id, ctx.req.wf_engine)
        # TODO: INSERT INTO wf_exec_log ...
        return RuntimeConstants.SUCCESS

    def update_wf_exec_log(self, ctx: WfExecLogCtx) -> int:
        logger.info("WfExecLogDao.update — id=%s status=%s", ctx.req.id, ctx.req.status)
        # TODO: UPDATE wf_exec_log SET status=?, final_status=?, final_status_dt=? WHERE id=?
        return RuntimeConstants.SUCCESS

    def find_recent_wf_exec_logs(self, ctx: WfExecLogCtx) -> int:
        logger.info("WfExecLogDao.find_recent — limit=%d category=%s", ctx.req.limit, ctx.req.dataset_category_filter)
        # TODO: SELECT * FROM wf_exec_log WHERE ... ORDER BY started_at DESC LIMIT ?
        return RuntimeConstants.SUCCESS

    def find_wf_exec_log_by_id(self, ctx: WfExecLogCtx) -> int:
        logger.info("WfExecLogDao.find_by_id — id=%s", ctx.req.id)
        # TODO: SELECT * FROM wf_exec_log WHERE id=?
        return RuntimeConstants.SUCCESS
