import json
from dao.dataset.interface import DatasetDao
from common.dtos.dataset_dto import DatasetCtx, DatasetRecord, PipelineStep
from common.constants.runtime_constants import RuntimeConstants
from common.db_pool import get_connection, put_connection
from common.logger import get_logger

logger = get_logger("dao.dataset")

DATASET_QUERY = """
    SELECT
        d.id, d.name, d.display_name, d.description,
        d.category, d.sub_category, d.status,
        d.source_endpoint_id, d.destination_endpoint_id, d.storage_endpoint_id,
        d.db_schema, d.db_table, d.total_rows,
        d.pipeline_steps_json, d.config_json,
        d.created_at, d.updated_at,
        src.name AS source_endpoint_name, src.source_location AS source_location,
        dest.name AS destination_endpoint_name, dest.destination_location AS destination_location,
        stor.name AS storage_endpoint_name, stor.destination_location AS storage_location
    FROM dataset d
    LEFT JOIN app_end_point_def src ON d.source_endpoint_id = src.id
    LEFT JOIN app_end_point_def dest ON d.destination_endpoint_id = dest.id
    LEFT JOIN app_end_point_def stor ON d.storage_endpoint_id = stor.id
"""


def _row_to_record(row) -> DatasetRecord:
    pipeline_steps_raw = row[13]
    if isinstance(pipeline_steps_raw, str):
        pipeline_steps_raw = json.loads(pipeline_steps_raw)
    steps = [PipelineStep(**s) for s in (pipeline_steps_raw or [])]

    config = row[14]
    if isinstance(config, str):
        config = json.loads(config)

    return DatasetRecord(
        id=row[0], name=row[1], display_name=row[2], description=row[3],
        category=row[4], sub_category=row[5], status=row[6],
        source_endpoint_id=row[7], destination_endpoint_id=row[8], storage_endpoint_id=row[9],
        db_schema=row[10], db_table=row[11], total_rows=row[12],
        pipeline_steps=steps, config_json=config,
        created_at=str(row[15]) if row[15] else None,
        updated_at=str(row[16]) if row[16] else None,
        source_endpoint_name=row[17], source_location=row[18],
        destination_endpoint_name=row[19], destination_location=row[20],
        storage_endpoint_name=row[21], storage_location=row[22],
    )


class DatasetDaoImpl(DatasetDao):

    def find_by_category(self, ctx: DatasetCtx) -> int:
        logger.info("DatasetDao.find_by_category — category=%s", ctx.category)
        conn = None
        try:
            conn = get_connection()
            cur = conn.cursor()
            sql = DATASET_QUERY + " WHERE d.category = %s ORDER BY d.name"
            cur.execute(sql, (ctx.category,))
            rows = cur.fetchall()
            cur.close()
            ctx.list_resp.datasets = [_row_to_record(r) for r in rows]
            return RuntimeConstants.SUCCESS
        except Exception as e:
            logger.error("DatasetDao.find_by_category — error: %s", e)
            ctx.list_resp.error_message = str(e)
            return RuntimeConstants.FATAL_ERROR
        finally:
            if conn:
                put_connection(conn)

    def find_by_name(self, ctx: DatasetCtx) -> int:
        logger.info("DatasetDao.find_by_name — name=%s", ctx.name)
        conn = None
        try:
            conn = get_connection()
            cur = conn.cursor()
            sql = DATASET_QUERY + " WHERE d.name = %s"
            cur.execute(sql, (ctx.name,))
            row = cur.fetchone()
            cur.close()
            if row is None:
                ctx.record.error_message = f"Dataset '{ctx.name}' not found"
                return RuntimeConstants.FAILURE
            ctx.record = _row_to_record(row)
            return RuntimeConstants.SUCCESS
        except Exception as e:
            logger.error("DatasetDao.find_by_name — error: %s", e)
            ctx.record.error_message = str(e)
            return RuntimeConstants.FATAL_ERROR
        finally:
            if conn:
                put_connection(conn)
