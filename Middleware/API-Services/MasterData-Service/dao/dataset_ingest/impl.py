import json
from dao.dataset_ingest.interface import DatasetIngestDao
from common.dtos.dataset_ingest_dto import DatasetIngestCtx
from common.constants.runtime_constants import RuntimeConstants
from common.config import AppConfig
from common.db_pool import get_connection, put_connection
from common.logger import get_logger

logger = get_logger("dao.dataset_ingest")

# Maps dataset_name to (schema, table, unique_columns, endpoint_def_name)
DATASET_REGISTRY = {
    "nike_products_66k": {
        "schema": "nike_products_66k",
        "table": "sizes",
        "unique_cols": ("gtin", "country_code"),
        "columns": [
            "style_color", "product_name", "country_code", "country_name",
            "gtin", "product_size", "stock_level", "price", "currency", "url", "scraped_at",
        ],
        "endpoint_def_name": "Nike Products 66K CSV File",
    },
}


class DatasetIngestDaoImpl(DatasetIngestDao):

    def _get_dataset_config(self, dataset_name: str) -> dict:
        config = DATASET_REGISTRY.get(dataset_name)
        if not config:
            raise ValueError(f"Unknown dataset: {dataset_name}. Registered: {list(DATASET_REGISTRY.keys())}")
        return config

    def upsert_batch(self, ctx: DatasetIngestCtx) -> int:
        logger.info("DatasetIngestDao.upsert_batch — dataset=%s rows=%d", ctx.req.dataset_name, len(ctx.req.rows))
        conn = None
        try:
            ds = self._get_dataset_config(ctx.req.dataset_name)
            schema = ds["schema"]
            table = ds["table"]
            columns = ds["columns"]
            unique_cols = ds["unique_cols"]

            col_list = ", ".join(columns)
            placeholders = ", ".join(["%s"] * len(columns))
            update_cols = [c for c in columns if c not in unique_cols]
            update_set = ", ".join(f"{c} = EXCLUDED.{c}" for c in update_cols)
            conflict_cols = ", ".join(unique_cols)

            upsert_sql = f"""
                INSERT INTO {schema}.{table} ({col_list})
                VALUES ({placeholders})
                ON CONFLICT ({conflict_cols}) DO UPDATE SET
                    {update_set},
                    inserted_at = NOW()
            """

            conn = get_connection()
            cur = conn.cursor()

            batch_params = []
            for row in ctx.req.rows:
                batch_params.append(tuple(
                    getattr(row, col, "") for col in columns
                ))

            cur.executemany(upsert_sql, batch_params)
            conn.commit()
            cur.close()

            ctx.batch_resp.rows_upserted = len(ctx.req.rows)
            logger.info("DatasetIngestDao.upsert_batch — upserted %d rows", len(ctx.req.rows))
            return RuntimeConstants.SUCCESS

        except Exception as e:
            logger.error("DatasetIngestDao.upsert_batch — error: %s", e)
            if conn:
                conn.rollback()
            ctx.batch_resp.error_message = str(e)
            return RuntimeConstants.FATAL_ERROR
        finally:
            if conn:
                put_connection(conn)

    def get_ingest_status(self, ctx: DatasetIngestCtx) -> int:
        logger.info("DatasetIngestDao.get_ingest_status — dataset=%s",
                     ctx.req.dataset_name if ctx.req else "unknown")
        conn = None
        try:
            dataset_name = ctx.req.dataset_name if ctx.req else "nike_products_66k"
            ds = self._get_dataset_config(dataset_name)
            endpoint_name = ds["endpoint_def_name"]

            conn = get_connection()
            cur = conn.cursor()
            cur.execute(
                "SELECT ingest_progress_json FROM app_end_point_def WHERE name = %s",
                (endpoint_name,),
            )
            row = cur.fetchone()
            cur.close()

            if row is None:
                ctx.status_resp.error_message = f"AppEndPointDef '{endpoint_name}' not found"
                return RuntimeConstants.FAILURE

            progress = row[0]
            if progress is None:
                ctx.status_resp.status = "never_started"
                ctx.status_resp.batch_size = AppConfig.DATASET_INGEST_BATCH_SIZE
                return RuntimeConstants.SUCCESS

            if isinstance(progress, str):
                progress = json.loads(progress)

            ctx.status_resp.total_rows_in_file = progress.get("total_rows_in_file", 0)
            ctx.status_resp.rows_imported = progress.get("rows_imported", 0)
            ctx.status_resp.last_csv_row_number = progress.get("last_csv_row_number", 0)
            ctx.status_resp.batch_size = progress.get("batch_size", AppConfig.DATASET_INGEST_BATCH_SIZE)
            ctx.status_resp.completed_files = progress.get("completed_files", [])
            ctx.status_resp.current_file = progress.get("current_file")
            ctx.status_resp.status = progress.get("status", "never_started")
            return RuntimeConstants.SUCCESS

        except Exception as e:
            logger.error("DatasetIngestDao.get_ingest_status — error: %s", e)
            ctx.status_resp.error_message = str(e)
            return RuntimeConstants.FATAL_ERROR
        finally:
            if conn:
                put_connection(conn)

    def update_ingest_progress(self, ctx: DatasetIngestCtx) -> int:
        logger.info("DatasetIngestDao.update_ingest_progress — dataset=%s", ctx.req.dataset_name)
        conn = None
        try:
            ds = self._get_dataset_config(ctx.req.dataset_name)
            endpoint_name = ds["endpoint_def_name"]

            conn = get_connection()
            cur = conn.cursor()

            cur.execute(
                "SELECT ingest_progress_json FROM app_end_point_def WHERE name = %s",
                (endpoint_name,),
            )
            row = cur.fetchone()
            if row is None:
                ctx.batch_resp.error_message = f"AppEndPointDef '{endpoint_name}' not found"
                return RuntimeConstants.FAILURE

            progress = row[0] or {}
            if isinstance(progress, str):
                progress = json.loads(progress)

            new_last_row = ctx.req.csv_row_offset + len(ctx.req.rows)
            prev_imported = progress.get("rows_imported", 0)
            new_imported = prev_imported + ctx.batch_resp.rows_upserted

            completed_files = progress.get("completed_files", [])
            is_file_done = new_last_row >= ctx.req.total_rows_in_file

            if is_file_done and ctx.req.file_name not in completed_files:
                completed_files.append(ctx.req.file_name)

            progress = {
                "total_rows_in_file": ctx.req.total_rows_in_file,
                "rows_imported": new_imported,
                "last_csv_row_number": new_last_row,
                "batch_size": AppConfig.DATASET_INGEST_BATCH_SIZE,
                "completed_files": completed_files,
                "current_file": None if is_file_done else ctx.req.file_name,
                "status": "completed" if is_file_done else "in_progress",
            }

            cur.execute(
                "UPDATE app_end_point_def SET ingest_progress_json = %s, updated_at = NOW() WHERE name = %s",
                (json.dumps(progress), endpoint_name),
            )
            conn.commit()
            cur.close()

            ctx.batch_resp.total_rows_imported = new_imported
            ctx.batch_resp.last_csv_row_number = new_last_row
            ctx.batch_resp.file_name = ctx.req.file_name
            ctx.batch_resp.status = progress["status"]

            return RuntimeConstants.SUCCESS

        except Exception as e:
            logger.error("DatasetIngestDao.update_ingest_progress — error: %s", e)
            if conn:
                conn.rollback()
            ctx.batch_resp.error_message = str(e)
            return RuntimeConstants.FATAL_ERROR
        finally:
            if conn:
                put_connection(conn)
