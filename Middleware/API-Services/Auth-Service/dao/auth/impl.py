import sqlite3
from dao.auth.interface import AuthDao
from common.dtos.auth_dto import AuthCtx
from common.constants.runtime_constants import RuntimeConstants
from common.config import AppConfig
from common.logger import get_logger

logger = get_logger("dao.auth")


class AuthDaoImpl(AuthDao):

    def _get_connection(self):
        return sqlite3.connect(AppConfig.SQLITE_DB_PATH)

    def find_user_by_username(self, ctx: AuthCtx) -> int:
        logger.info("AuthDao.find_user_by_username — username=%s", ctx.req.username)
        try:
            conn = self._get_connection()
            cursor = conn.cursor()
            cursor.execute(
                "SELECT user_id, email, username, password, first_name, last_name, user_type, main_role "
                "FROM app_user WHERE username = ? AND is_active = 1",
                (ctx.req.username,)
            )
            row = cursor.fetchone()
            conn.close()

            if row is None:
                logger.warning("AuthDao.find_user_by_username — not found — username=%s", ctx.req.username)
                return RuntimeConstants.FAILURE

            ctx.user_row = {
                "user_id": row[0],
                "email": row[1],
                "username": row[2],
                "password": row[3],
                "first_name": row[4],
                "last_name": row[5],
                "user_type": row[6],
                "main_role": row[7],
            }
            logger.info("AuthDao.find_user_by_username — found — user_id=%d", row[0])
            return RuntimeConstants.SUCCESS
        except Exception as e:
            logger.error("AuthDao.find_user_by_username — error: %s", str(e))
            return RuntimeConstants.FATAL_ERROR

    def save_user(self, ctx: AuthCtx) -> int:
        logger.info("AuthDao.save_user — username=%s", ctx.req.username)
        try:
            conn = self._get_connection()
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO app_user (email, username, password, first_name, last_name, user_type, main_role) "
                "VALUES (?, ?, ?, ?, ?, ?, ?)",
                (
                    getattr(ctx, 'email', f"{ctx.req.username}@ecommerce.local"),
                    ctx.req.username,
                    ctx.req.password,
                    getattr(ctx, 'first_name', ctx.req.username),
                    getattr(ctx, 'last_name', 'User'),
                    'Individual',
                    'User',
                )
            )
            conn.commit()
            conn.close()
            logger.info("AuthDao.save_user — success — username=%s", ctx.req.username)
            return RuntimeConstants.SUCCESS
        except Exception as e:
            logger.error("AuthDao.save_user — error: %s", str(e))
            return RuntimeConstants.FATAL_ERROR
