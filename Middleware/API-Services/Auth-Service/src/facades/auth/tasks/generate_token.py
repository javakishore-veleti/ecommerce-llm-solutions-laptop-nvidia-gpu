from src.facades.auth.tasks.interface import AuthTask
from src.common.dtos.auth_dto import AuthCtx
from src.common.constants.runtime_constants import RuntimeConstants
from src.common.logger import get_logger

logger = get_logger("tasks.generate_token")


class GenerateTokenTask(AuthTask):

    def execute(self, ctx: AuthCtx) -> int:
        logger.info("GenerateTokenTask — start — username=%s", ctx.req.username)
        # TODO: generate JWT token
        ctx.resp.access_token = "jwt-token-placeholder"
        ctx.resp.token_type = "bearer"
        logger.info("GenerateTokenTask — end — token generated")
        return RuntimeConstants.SUCCESS
