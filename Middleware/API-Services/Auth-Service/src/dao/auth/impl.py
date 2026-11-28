from src.dao.auth.interface import AuthDao
from src.common.dtos.auth_dto import AuthCtx
from src.common.constants.runtime_constants import RuntimeConstants
from src.common.logger import get_logger

logger = get_logger("dao.auth")


class AuthDaoImpl(AuthDao):

    def find_user_by_username(self, ctx: AuthCtx) -> int:
        logger.info("AuthDao.find_user_by_username — username=%s", ctx.req.username)
        # TODO: query database for user by ctx.req.username
        return RuntimeConstants.SUCCESS

    def save_user(self, ctx: AuthCtx) -> int:
        logger.info("AuthDao.save_user — username=%s", ctx.req.username)
        # TODO: insert user into database
        return RuntimeConstants.SUCCESS
