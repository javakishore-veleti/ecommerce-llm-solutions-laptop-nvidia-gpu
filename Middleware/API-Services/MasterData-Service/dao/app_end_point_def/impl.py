import json
from dao.app_end_point_def.interface import AppEndPointDefDao
from common.dtos.app_end_point_def_dto import AppEndPointDefCtx, AppEndPointDefResp
from common.constants.runtime_constants import RuntimeConstants
from common.db_pool import get_connection, put_connection
from common.logger import get_logger

logger = get_logger("dao.app_end_point_def")


class AppEndPointDefDaoImpl(AppEndPointDefDao):

    def find_recent_app_end_point_defs(self, ctx: AppEndPointDefCtx) -> int:
        logger.info("AppEndPointDefDao.find_recent — limit=%d", ctx.req.limit)
        conn = None
        try:
            conn = get_connection()
            cur = conn.cursor()

            where_clauses = []
            params = []

            if ctx.req.name_filter:
                where_clauses.append("LOWER(name) LIKE LOWER(%s)")
                params.append(f"%{ctx.req.name_filter}%")
            if ctx.req.category_filter:
                where_clauses.append("LOWER(category) LIKE LOWER(%s)")
                params.append(f"%{ctx.req.category_filter}%")
            if ctx.req.end_point_type_filter:
                where_clauses.append("end_point_type = %s")
                params.append(ctx.req.end_point_type_filter)
            if ctx.req.created_at_from:
                where_clauses.append("created_at >= %s")
                params.append(ctx.req.created_at_from)
            if ctx.req.created_at_to:
                where_clauses.append("created_at <= %s")
                params.append(ctx.req.created_at_to)
            if ctx.req.updated_at_from:
                where_clauses.append("updated_at >= %s")
                params.append(ctx.req.updated_at_from)
            if ctx.req.updated_at_to:
                where_clauses.append("updated_at <= %s")
                params.append(ctx.req.updated_at_to)

            where_sql = (" WHERE " + " AND ".join(where_clauses)) if where_clauses else ""
            sql = f"""
                SELECT id, name, description, end_point_type, source_location, destination_location,
                       category, sub_category, primary_tag, secondary_tag, third_tag,
                       other_tags_json_list, created_at, updated_at
                FROM app_end_point_def
                {where_sql}
                ORDER BY updated_at DESC
                LIMIT %s
            """
            params.append(ctx.req.limit)
            cur.execute(sql, params)
            rows = cur.fetchall()
            cur.close()

            ctx.list_resp.endpoints = [self._row_to_resp(row) for row in rows]
            return RuntimeConstants.SUCCESS

        except Exception as e:
            logger.error("AppEndPointDefDao.find_recent — error: %s", e)
            ctx.list_resp.error_message = str(e)
            return RuntimeConstants.FATAL_ERROR
        finally:
            if conn:
                put_connection(conn)

    def find_app_end_point_def_by_id(self, ctx: AppEndPointDefCtx) -> int:
        logger.info("AppEndPointDefDao.find_by_id — id=%s", ctx.req.id)
        conn = None
        try:
            conn = get_connection()
            cur = conn.cursor()
            cur.execute("""
                SELECT id, name, description, end_point_type, source_location, destination_location,
                       category, sub_category, primary_tag, secondary_tag, third_tag,
                       other_tags_json_list, created_at, updated_at
                FROM app_end_point_def
                WHERE id = %s
            """, (ctx.req.id,))
            row = cur.fetchone()
            cur.close()

            if row is None:
                ctx.resp.error_message = f"App endpoint def not found: id={ctx.req.id}"
                return RuntimeConstants.FAILURE

            ctx.resp = self._row_to_resp(row)
            return RuntimeConstants.SUCCESS

        except Exception as e:
            logger.error("AppEndPointDefDao.find_by_id — error: %s", e)
            ctx.resp.error_message = str(e)
            return RuntimeConstants.FATAL_ERROR
        finally:
            if conn:
                put_connection(conn)

    def create_app_end_point_def(self, ctx: AppEndPointDefCtx) -> int:
        logger.info("AppEndPointDefDao.create — name=%s", ctx.req.name)
        conn = None
        try:
            conn = get_connection()
            cur = conn.cursor()
            tags_json = json.dumps(ctx.req.other_tags_json_list) if ctx.req.other_tags_json_list else None
            cur.execute("""
                INSERT INTO app_end_point_def
                    (name, description, end_point_type, source_location, destination_location,
                     category, sub_category, primary_tag, secondary_tag, third_tag, other_tags_json_list)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                RETURNING id, created_at, updated_at
            """, (
                ctx.req.name, ctx.req.description, ctx.req.end_point_type,
                ctx.req.source_location, ctx.req.destination_location,
                ctx.req.category, ctx.req.sub_category,
                ctx.req.primary_tag, ctx.req.secondary_tag, ctx.req.third_tag,
                tags_json,
            ))
            row = cur.fetchone()
            conn.commit()
            cur.close()

            ctx.resp = AppEndPointDefResp(
                id=row[0],
                name=ctx.req.name,
                description=ctx.req.description,
                end_point_type=ctx.req.end_point_type,
                source_location=ctx.req.source_location,
                destination_location=ctx.req.destination_location,
                category=ctx.req.category,
                sub_category=ctx.req.sub_category,
                primary_tag=ctx.req.primary_tag,
                secondary_tag=ctx.req.secondary_tag,
                third_tag=ctx.req.third_tag,
                other_tags_json_list=ctx.req.other_tags_json_list,
                created_at=str(row[1]),
                updated_at=str(row[2]),
            )
            return RuntimeConstants.SUCCESS

        except Exception as e:
            logger.error("AppEndPointDefDao.create — error: %s", e)
            if conn:
                conn.rollback()
            ctx.resp.error_message = str(e)
            return RuntimeConstants.FATAL_ERROR
        finally:
            if conn:
                put_connection(conn)

    @staticmethod
    def _row_to_resp(row) -> AppEndPointDefResp:
        tags = row[11]
        if isinstance(tags, str):
            tags = json.loads(tags)
        return AppEndPointDefResp(
            id=row[0],
            name=row[1],
            description=row[2],
            end_point_type=row[3],
            source_location=row[4],
            destination_location=row[5],
            category=row[6],
            sub_category=row[7],
            primary_tag=row[8],
            secondary_tag=row[9],
            third_tag=row[10],
            other_tags_json_list=tags if isinstance(tags, list) else None,
            created_at=str(row[12]) if row[12] else None,
            updated_at=str(row[13]) if row[13] else None,
        )
