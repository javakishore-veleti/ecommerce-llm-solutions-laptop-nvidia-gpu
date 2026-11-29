from dao.airflow_sync.interface import AirflowSyncDao
from common.dtos.airflow_sync_dto import AirflowSyncCtx
from common.constants.runtime_constants import RuntimeConstants
from common.db_pool import get_connection, put_connection
from common.logger import get_logger

logger = get_logger("dao.airflow_sync")


class AirflowSyncDaoImpl(AirflowSyncDao):

    def get_last_synced_at(self, ctx: AirflowSyncCtx) -> int:
        logger.info("AirflowSyncDao.get_last_synced_at")
        try:
            conn = get_connection()
            with conn.cursor() as cur:
                cur.execute("SELECT synced_at FROM airflow_sync_history ORDER BY synced_at DESC LIMIT 1")
                row = cur.fetchone()
            put_connection(conn)
            if row:
                ctx.last_synced_at = row[0].isoformat()
            return RuntimeConstants.SUCCESS
        except Exception as e:
            logger.error("AirflowSyncDao.get_last_synced_at failed — %s", e)
            return RuntimeConstants.FAILURE

    def record_sync(self, ctx: AirflowSyncCtx) -> int:
        logger.info("AirflowSyncDao.record_sync — synced=%d failed=%d",
                     ctx.sync_resp.synced, ctx.sync_resp.failed)
        try:
            conn = get_connection()
            with conn.cursor() as cur:
                cur.execute(
                    "INSERT INTO airflow_sync_history (synced_count, failed_count) VALUES (%s, %s) RETURNING synced_at",
                    (ctx.sync_resp.synced, ctx.sync_resp.failed),
                )
                row = cur.fetchone()
            conn.commit()
            put_connection(conn)
            if row:
                ctx.sync_resp.synced_at = row[0].isoformat()
            return RuntimeConstants.SUCCESS
        except Exception as e:
            logger.error("AirflowSyncDao.record_sync failed — %s", e)
            return RuntimeConstants.FAILURE
