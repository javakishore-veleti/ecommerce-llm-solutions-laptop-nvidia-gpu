import json
from dao.nike_dataset_ingest.interface import NikeDatasetIngestDao
from common.dtos.nike_dataset_ingest_dto import NikeDatasetIngestCtx
from common.constants.runtime_constants import RuntimeConstants
from common.config import AppConfig
from common.db_pool import get_connection, put_connection
from common.logger import get_logger

logger = get_logger("dao.nike_dataset_ingest")

NIKE_66K_ENDPOINT_NAME = "Nike Products 66K CSV File"


class NikeDatasetIngestDaoImpl(NikeDatasetIngestDao):

    def upsert_batch(self, ctx: NikeDatasetIngestCtx) -> int:
        logger.info("NikeDatasetIngestDao.upsert_batch — rows=%d", len(ctx.req.rows))
        schema = AppConfig.POSTGRES_SCHEMA_NIKE_PRODUCTS_66K
        conn = None
        try:
            conn = get_connection()
            cur = conn.cursor()

            upsert_sql = f"""
                INSERT INTO {schema}.sizes
                    (style_color, product_name, country_code, country_name,
                     gtin, nike_size, stock_level, price, currency, url, scraped_at)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (gtin, country_code) DO UPDATE SET
                    style_color = EXCLUDED.style_color,
                    product_name = EXCLUDED.product_name,
                    country_name = EXCLUDED.country_name,
                    nike_size = EXCLUDED.nike_size,
                    stock_level = EXCLUDED.stock_level,
                    price = EXCLUDED.price,
                    currency = EXCLUDED.currency,
                    url = EXCLUDED.url,
                    scraped_at = EXCLUDED.scraped_at,
                    inserted_at = NOW()
            """

            batch_params = []
            for row in ctx.req.rows:
                batch_params.append((
                    row.style_color, row.product_name, row.country_code,
                    row.country_name, row.gtin, row.nike_size, row.stock_level,
                    row.price, row.currency, row.url, row.scraped_at,
                ))

            cur.executemany(upsert_sql, batch_params)
            conn.commit()
            cur.close()

            ctx.batch_resp.rows_upserted = len(ctx.req.rows)
            logger.info("NikeDatasetIngestDao.upsert_batch — upserted %d rows", len(ctx.req.rows))
            return RuntimeConstants.SUCCESS

        except Exception as e:
            logger.error("NikeDatasetIngestDao.upsert_batch — error: %s", e)
            if conn:
                conn.rollback()
            ctx.batch_resp.error_message = str(e)
            return RuntimeConstants.FATAL_ERROR
        finally:
            if conn:
                put_connection(conn)

    def get_ingest_status(self, ctx: NikeDatasetIngestCtx) -> int:
        logger.info("NikeDatasetIngestDao.get_ingest_status")
        conn = None
        try:
            conn = get_connection()
            cur = conn.cursor()
            cur.execute(
                "SELECT ingest_progress_json FROM app_end_point_def WHERE name = %s",
                (NIKE_66K_ENDPOINT_NAME,),
            )
            row = cur.fetchone()
            cur.close()

            if row is None:
                ctx.status_resp.error_message = f"AppEndPointDef '{NIKE_66K_ENDPOINT_NAME}' not found"
                return RuntimeConstants.FAILURE

            progress = row[0]
            if progress is None:
                ctx.status_resp.status = "never_started"
                ctx.status_resp.batch_size = AppConfig.NIKE_PRODUCTS_66K_INGEST_BATCH_SIZE
                return RuntimeConstants.SUCCESS

            if isinstance(progress, str):
                progress = json.loads(progress)

            ctx.status_resp.total_rows_in_file = progress.get("total_rows_in_file", 0)
            ctx.status_resp.rows_imported = progress.get("rows_imported", 0)
            ctx.status_resp.last_csv_row_number = progress.get("last_csv_row_number", 0)
            ctx.status_resp.batch_size = progress.get("batch_size", AppConfig.NIKE_PRODUCTS_66K_INGEST_BATCH_SIZE)
            ctx.status_resp.completed_files = progress.get("completed_files", [])
            ctx.status_resp.current_file = progress.get("current_file")
            ctx.status_resp.status = progress.get("status", "never_started")
            return RuntimeConstants.SUCCESS

        except Exception as e:
            logger.error("NikeDatasetIngestDao.get_ingest_status — error: %s", e)
            ctx.status_resp.error_message = str(e)
            return RuntimeConstants.FATAL_ERROR
        finally:
            if conn:
                put_connection(conn)

    def update_ingest_progress(self, ctx: NikeDatasetIngestCtx) -> int:
        logger.info("NikeDatasetIngestDao.update_ingest_progress")
        conn = None
        try:
            conn = get_connection()
            cur = conn.cursor()

            # Read current progress
            cur.execute(
                "SELECT ingest_progress_json FROM app_end_point_def WHERE name = %s",
                (NIKE_66K_ENDPOINT_NAME,),
            )
            row = cur.fetchone()
            if row is None:
                ctx.batch_resp.error_message = f"AppEndPointDef '{NIKE_66K_ENDPOINT_NAME}' not found"
                return RuntimeConstants.FAILURE

            progress = row[0] or {}
            if isinstance(progress, str):
                progress = json.loads(progress)

            # Update progress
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
                "batch_size": AppConfig.NIKE_PRODUCTS_66K_INGEST_BATCH_SIZE,
                "completed_files": completed_files,
                "current_file": None if is_file_done else ctx.req.file_name,
                "status": "completed" if is_file_done else "in_progress",
            }

            cur.execute(
                "UPDATE app_end_point_def SET ingest_progress_json = %s, updated_at = NOW() WHERE name = %s",
                (json.dumps(progress), NIKE_66K_ENDPOINT_NAME),
            )
            conn.commit()
            cur.close()

            ctx.batch_resp.total_rows_imported = new_imported
            ctx.batch_resp.last_csv_row_number = new_last_row
            ctx.batch_resp.file_name = ctx.req.file_name
            ctx.batch_resp.status = progress["status"]

            return RuntimeConstants.SUCCESS

        except Exception as e:
            logger.error("NikeDatasetIngestDao.update_ingest_progress — error: %s", e)
            if conn:
                conn.rollback()
            ctx.batch_resp.error_message = str(e)
            return RuntimeConstants.FATAL_ERROR
        finally:
            if conn:
                put_connection(conn)
