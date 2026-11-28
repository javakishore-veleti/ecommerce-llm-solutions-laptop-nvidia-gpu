from facades.auth.tasks.interface import AuthTask
from common.dtos.auth_dto import AuthCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger
from dao.objects_factory import DaoObjectsFactory
from dao.auth.interface import AuthDao

logger = get_logger("tasks.validate_creds")


class ValidateCredsTask(AuthTask):

    def __init__(self):
        self._auth_dao: AuthDao = DaoObjectsFactory().lookup(AuthDao)

    def execute(self, ctx: AuthCtx) -> int:
        logger.info("ValidateCredsTask — start — username=%s", ctx.req.username)
        result = self._auth_dao.find_user_by_username(ctx)
        if result != RuntimeConstants.SUCCESS:
            logger.warning("ValidateCredsTask — user not found — username=%s", ctx.req.username)
            ctx.resp.error_message = "Invalid credentials"
            return RuntimeConstants.FAILURE

        # Verify password (plain text comparison for local dev)
        if ctx.user_row.get("password") != ctx.req.password:
            logger.warning("ValidateCredsTask — wrong password — username=%s", ctx.req.username)
            ctx.resp.error_message = "Invalid credentials"
            return RuntimeConstants.FAILURE

        logger.info("ValidateCredsTask — end — SUCCESS")
        return RuntimeConstants.SUCCESS
