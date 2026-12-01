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
        d.category, d.sub_category,
        d.db_schema, d.db_table, d.total_rows,
        d.pipeline_steps_json, d.config_json,
        d.created_at, d.updated_at,
        d.raw_data_import_status, d.raw_data_import_endpoint_id,
        d.raw_data_persist_status, d.raw_data_persist_endpoint_id,
        d.vector_db_index_status, d.vector_db_index_name, d.vector_db_endpoint_id,
        d.datalake_status, d.datalake_endpoint_id,
        imp.name AS raw_data_import_endpoint_name,
        imp.source_location AS raw_data_import_endpoint_location,
        per.name AS raw_data_persist_endpoint_name,
        per.destination_location AS raw_data_persist_endpoint_location,
        vec.name AS vector_db_endpoint_name,
        vec.destination_location AS vector_db_endpoint_location,
        dl.name AS datalake_endpoint_name,
        dl.destination_location AS datalake_endpoint_location
    FROM dataset d
    LEFT JOIN app_end_point_def imp ON d.raw_data_import_endpoint_id = imp.id
    LEFT JOIN app_end_point_def per ON d.raw_data_persist_endpoint_id = per.id
    LEFT JOIN app_end_point_def vec ON d.vector_db_endpoint_id = vec.id
    LEFT JOIN app_end_point_def dl ON d.datalake_endpoint_id = dl.id
"""


def _row_to_record(row) -> DatasetRecord:
    pipeline_steps_raw = row[9]
    if isinstance(pipeline_steps_raw, str):
        pipeline_steps_raw = json.loads(pipeline_steps_raw)
    steps = [PipelineStep(**s) for s in (pipeline_steps_raw or [])]

    config = row[10]
    if isinstance(config, str):
        config = json.loads(config)

    return DatasetRecord(
        id=row[0], name=row[1], display_name=row[2], description=row[3],
        category=row[4], sub_category=row[5],
        db_schema=row[6], db_table=row[7], total_rows=row[8],
        pipeline_steps=steps, config_json=config,
        created_at=str(row[11]) if row[11] else None,
        updated_at=str(row[12]) if row[12] else None,
        # Phase statuses and endpoint IDs
        raw_data_import_status=row[13],
        raw_data_import_endpoint_id=row[14],
        raw_data_persist_status=row[15],
        raw_data_persist_endpoint_id=row[16],
        vector_db_index_status=row[17],
        vector_db_index_name=row[18],
        vector_db_endpoint_id=row[19],
        datalake_status=row[20],
        datalake_endpoint_id=row[21],
        # Resolved endpoint names and locations
        raw_data_import_endpoint_name=row[22],
        raw_data_import_endpoint_location=row[23],
        raw_data_persist_endpoint_name=row[24],
        raw_data_persist_endpoint_location=row[25],
        vector_db_endpoint_name=row[26],
        vector_db_endpoint_location=row[27],
        datalake_endpoint_name=row[28],
        datalake_endpoint_location=row[29],
    )


VALID_DATAZONE_TYPES = {
    "raw_data_import": "raw_data_import_status",
    "raw_data_persist": "raw_data_persist_status",
    "vector_db_index": "vector_db_index_status",
    "datalake": "datalake_status",
}

DATAZONE_ENDPOINT_COLUMNS = {
    "raw_data_import": "raw_data_import_endpoint_id",
    "raw_data_persist": "raw_data_persist_endpoint_id",
    "vector_db_index": "vector_db_endpoint_id",
    "datalake": "datalake_endpoint_id",
}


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

    def update_phase_status(self, ctx: DatasetCtx) -> int:
        req = ctx.phase_req
        logger.info("DatasetDao.update_phase_status — name=%s datazone=%s status=%s",
                     ctx.name, req.datazone_type, req.status)
        column = VALID_DATAZONE_TYPES.get(req.datazone_type)
        if not column:
            ctx.phase_resp.error_message = f"Invalid datazone_type: {req.datazone_type}. Valid: {list(VALID_DATAZONE_TYPES.keys())}"
            return RuntimeConstants.FAILURE
        conn = None
        try:
            conn = get_connection()
            cur = conn.cursor()
            parts = [f"{column} = %s", "updated_at = NOW()"]
            params = [req.status]
            if req.total_rows is not None:
                parts.append("total_rows = %s")
                params.append(req.total_rows)
            if req.endpoint_id is not None:
                ep_col = DATAZONE_ENDPOINT_COLUMNS.get(req.datazone_type)
                if ep_col:
                    parts.append(f"{ep_col} = %s")
                    params.append(req.endpoint_id)
            params.append(ctx.name)
            sql = f"UPDATE dataset SET {', '.join(parts)} WHERE name = %s RETURNING name"
            cur.execute(sql, params)
            row = cur.fetchone()
            conn.commit()
            cur.close()
            if row is None:
                ctx.phase_resp.error_message = f"Dataset '{ctx.name}' not found"
                return RuntimeConstants.FAILURE
            ctx.phase_resp.dataset_name = ctx.name
            ctx.phase_resp.datazone_type = req.datazone_type
            ctx.phase_resp.status = req.status
            return RuntimeConstants.SUCCESS
        except Exception as e:
            logger.error("DatasetDao.update_phase_status — error: %s", e)
            if conn:
                conn.rollback()
            ctx.phase_resp.error_message = str(e)
            return RuntimeConstants.FATAL_ERROR
        finally:
            if conn:
                put_connection(conn)
