from src.facades.auth.interface import AuthFacade
from src.facades.auth.tasks.validate_creds import ValidateCredsTask
from src.facades.auth.tasks.generate_token import GenerateTokenTask
from src.common.dtos.auth_dto import AuthCtx
from src.common.constants.runtime_constants import RuntimeConstants
from src.common.logger import get_logger

logger = get_logger("facades.auth")


class AuthFacadeImpl(AuthFacade):

    def __init__(self):
        self._validate_creds_task = ValidateCredsTask()
        self._generate_token_task = GenerateTokenTask()

    def login(self, ctx: AuthCtx) -> int:
        logger.info("AuthFacade.login — start — username=%s", ctx.req.username)

        logger.debug("Running ValidateCredsTask")
        result = self._validate_creds_task.execute(ctx)
        if result != RuntimeConstants.SUCCESS:
            logger.warning("AuthFacade.login — ValidateCredsTask returned %d", result)
            return result
        if result == RuntimeConstants.SKIP_NEXT_TASK:
            logger.info("AuthFacade.login — SKIP_NEXT_TASK after ValidateCredsTask")
            return RuntimeConstants.SUCCESS

        logger.debug("Running GenerateTokenTask")
        result = self._generate_token_task.execute(ctx)

        logger.info("AuthFacade.login — end — result=%d", result)
        return result

    def register(self, ctx: AuthCtx) -> int:
        logger.info("AuthFacade.register — start — username=%s", ctx.req.username)
        # TODO: implement registration flow with tasks
        return RuntimeConstants.SUCCESS
