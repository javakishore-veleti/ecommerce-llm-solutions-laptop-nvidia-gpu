import json
from dao.wf_exec_log.interface import WfExecLogDao
from common.dtos.wf_exec_log_dto import WfExecLogCtx, WfExecLogResp
from common.constants.runtime_constants import RuntimeConstants
from common.db_pool import get_connection, put_connection
from common.logger import get_logger

logger = get_logger("dao.wf_exec_log")


def _row_to_resp(row, columns) -> WfExecLogResp:
    d = dict(zip(columns, row))
    for key in ("input_data_json", "runtime_data_json", "comments_json"):
        if d.get(key) and isinstance(d[key], str):
            d[key] = json.loads(d[key])
    for key in ("started_at", "final_status_dt"):
        if d.get(key):
            d[key] = d[key].isoformat()
    return WfExecLogResp(**d)


COLUMNS = "id, wf_id, wf_engine, dataset_category, dataset_sub_category, started_at, final_status_dt, final_status, status, purpose, input_data_json, runtime_data_json, comments_json"
COLUMN_LIST = [c.strip() for c in COLUMNS.split(",")]


class WfExecLogDaoImpl(WfExecLogDao):

    def create_wf_exec_log(self, ctx: WfExecLogCtx) -> int:
        logger.info("WfExecLogDao.create — wf_id=%s engine=%s", ctx.req.wf_id, ctx.req.wf_engine)
        try:
            conn = get_connection()
            with conn.cursor() as cur:
                cur.execute(
                    f"""INSERT INTO wf_exec_log (wf_id, wf_engine, dataset_category, dataset_sub_category, status, purpose, input_data_json)
                        VALUES (%s, %s, %s, %s, %s, %s, %s)
                        RETURNING {COLUMNS}""",
                    (ctx.req.wf_id, ctx.req.wf_engine, ctx.req.dataset_category,
                     ctx.req.dataset_sub_category, ctx.req.status or "running",
                     ctx.req.purpose,
                     json.dumps(ctx.req.input_data_json) if ctx.req.input_data_json else None),
                )
                row = cur.fetchone()
            conn.commit()
            put_connection(conn)
            if row:
                ctx.resp = _row_to_resp(row, COLUMN_LIST)
            return RuntimeConstants.SUCCESS
        except Exception as e:
            logger.error("WfExecLogDao.create failed — %s", e)
            ctx.resp.error_message = str(e)
            return RuntimeConstants.FATAL_ERROR

    def update_wf_exec_log(self, ctx: WfExecLogCtx) -> int:
        logger.info("WfExecLogDao.update — id=%s status=%s", ctx.req.id, ctx.req.status)
        try:
            conn = get_connection()
            with conn.cursor() as cur:
                cur.execute(
                    f"""UPDATE wf_exec_log
                        SET status = %s, final_status = %s, final_status_dt = NOW(),
                            runtime_data_json = %s, comments_json = %s
                        WHERE id = %s
                        RETURNING {COLUMNS}""",
                    (ctx.req.status, ctx.req.final_status,
                     json.dumps(ctx.req.runtime_data_json) if ctx.req.runtime_data_json else None,
                     json.dumps(ctx.req.comments_json) if ctx.req.comments_json else None,
                     ctx.req.id),
                )
                row = cur.fetchone()
            conn.commit()
            put_connection(conn)
            if row:
                ctx.resp = _row_to_resp(row, COLUMN_LIST)
            else:
                ctx.resp.error_message = f"Log id={ctx.req.id} not found"
                return RuntimeConstants.FAILURE
            return RuntimeConstants.SUCCESS
        except Exception as e:
            logger.error("WfExecLogDao.update failed — %s", e)
            ctx.resp.error_message = str(e)
            return RuntimeConstants.FATAL_ERROR

    def find_recent_wf_exec_logs(self, ctx: WfExecLogCtx) -> int:
        logger.info("WfExecLogDao.find_recent — limit=%d category=%s", ctx.req.limit, ctx.req.dataset_category_filter)
        try:
            conn = get_connection()
            conditions = []
            params = []
            if ctx.req.dataset_category_filter:
                conditions.append("dataset_category = %s")
                params.append(ctx.req.dataset_category_filter)
            if ctx.req.dataset_sub_category_filter:
                conditions.append("dataset_sub_category = %s")
                params.append(ctx.req.dataset_sub_category_filter)
            if ctx.req.status_filter:
                conditions.append("(status = %s OR final_status = %s)")
                params.extend([ctx.req.status_filter, ctx.req.status_filter])
            if ctx.req.wf_engine:
                conditions.append("wf_engine = %s")
                params.append(ctx.req.wf_engine)
            if ctx.req.wf_id:
                conditions.append("wf_id ILIKE %s")
                params.append(f"%{ctx.req.wf_id}%")
            if ctx.req.started_at_from:
                conditions.append("started_at >= %s")
                params.append(ctx.req.started_at_from)
            if ctx.req.started_at_to:
                conditions.append("started_at <= %s")
                params.append(ctx.req.started_at_to)

            where = f"WHERE {' AND '.join(conditions)}" if conditions else ""
            params.append(ctx.req.limit)

            with conn.cursor() as cur:
                cur.execute(f"SELECT {COLUMNS} FROM wf_exec_log {where} ORDER BY started_at DESC LIMIT %s", params)
                rows = cur.fetchall()
            put_connection(conn)
            ctx.list_resp.logs = [_row_to_resp(row, COLUMN_LIST) for row in rows]
            return RuntimeConstants.SUCCESS
        except Exception as e:
            logger.error("WfExecLogDao.find_recent failed — %s", e)
            ctx.list_resp.error_message = str(e)
            return RuntimeConstants.FATAL_ERROR

    def find_wf_exec_log_by_id(self, ctx: WfExecLogCtx) -> int:
        logger.info("WfExecLogDao.find_by_id — id=%s", ctx.req.id)
        try:
            conn = get_connection()
            with conn.cursor() as cur:
                cur.execute(f"SELECT {COLUMNS} FROM wf_exec_log WHERE id = %s", (ctx.req.id,))
                row = cur.fetchone()
            put_connection(conn)
            if row:
                ctx.resp = _row_to_resp(row, COLUMN_LIST)
            else:
                ctx.resp.error_message = f"Log id={ctx.req.id} not found"
                return RuntimeConstants.FAILURE
            return RuntimeConstants.SUCCESS
        except Exception as e:
            logger.error("WfExecLogDao.find_by_id failed — %s", e)
            ctx.resp.error_message = str(e)
            return RuntimeConstants.FATAL_ERROR
