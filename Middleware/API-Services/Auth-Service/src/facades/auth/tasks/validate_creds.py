from src.facades.auth.tasks.interface import AuthTask
from src.common.dtos.auth_dto import AuthCtx
from src.common.constants.runtime_constants import RuntimeConstants
from src.common.logger import get_logger
from src.dao.objects_factory import DaoObjectsFactory
from src.dao.auth.interface import AuthDao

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
        logger.info("ValidateCredsTask — end — SUCCESS")
        return RuntimeConstants.SUCCESS
