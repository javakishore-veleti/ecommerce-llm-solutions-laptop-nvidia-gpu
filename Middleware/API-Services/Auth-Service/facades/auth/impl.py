from facades.auth.interface import AuthFacade
from facades.auth.tasks.validate_creds import ValidateCredsTask
from facades.auth.tasks.generate_token import GenerateTokenTask
from common.dtos.auth_dto import AuthCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger
from common.otel.otel_factory import OtelFactory
from common.otel.otel_dtos import OtelSpanCtx, OtelMetricCtx, OtelLogCtx

logger = get_logger("facades.auth")

SERVICE_NAME = "Auth-Service"
ASPECT = "auth"


class AuthFacadeImpl(AuthFacade):

    def __init__(self):
        self._validate_creds_task = ValidateCredsTask()
        self._generate_token_task = GenerateTokenTask()
        self._otel = OtelFactory().lookup()

    def login(self, ctx: AuthCtx) -> int:
        logger.info("AuthFacade.login — start — username=%s", ctx.req.username)

        # Start span
        span_ctx = OtelSpanCtx()
        span_ctx.span_name = "auth.facade.login"
        span_ctx.service_name = SERVICE_NAME
        span_ctx.layer = "facade"
        span_ctx.aspect = ASPECT
        span_ctx.operation = "login"
        span_ctx.attributes = {"username": ctx.req.username}
        self._otel.start_span(span_ctx)

        # Structured log — entry
        log_ctx = OtelLogCtx()
        log_ctx.level = "INFO"
        log_ctx.message = f"AuthFacade.login start — username={ctx.req.username}"
        log_ctx.service_name = SERVICE_NAME
        log_ctx.aspect = ASPECT
        log_ctx.layer = "facade"
        log_ctx.operation = "login"
        self._otel.log(log_ctx)

        logger.debug("Running ValidateCredsTask")
        result = self._validate_creds_task.execute(ctx)
        if result != RuntimeConstants.SUCCESS:
            logger.warning("AuthFacade.login — ValidateCredsTask returned %d", result)
            span_ctx.result_code = result
            span_ctx.error_message = f"ValidateCredsTask failed with code {result}"
            self._otel.end_span(span_ctx)
            self._record_login_metric(result="failure")
            return result
        if result == RuntimeConstants.SKIP_NEXT_TASK:
            logger.info("AuthFacade.login — SKIP_NEXT_TASK after ValidateCredsTask")
            span_ctx.result_code = RuntimeConstants.SUCCESS
            self._otel.end_span(span_ctx)
            self._record_login_metric(result="success")
            return RuntimeConstants.SUCCESS

        logger.debug("Running GenerateTokenTask")
        result = self._generate_token_task.execute(ctx)

        logger.info("AuthFacade.login — end — result=%d", result)
        span_ctx.result_code = result
        self._otel.end_span(span_ctx)
        self._record_login_metric(result="success" if result == RuntimeConstants.SUCCESS else "failure")
        return result

    def register(self, ctx: AuthCtx) -> int:
        logger.info("AuthFacade.register — start — username=%s", ctx.req.username)

        # Start span
        span_ctx = OtelSpanCtx()
        span_ctx.span_name = "auth.facade.register"
        span_ctx.service_name = SERVICE_NAME
        span_ctx.layer = "facade"
        span_ctx.aspect = ASPECT
        span_ctx.operation = "register"
        span_ctx.attributes = {"username": ctx.req.username}
        self._otel.start_span(span_ctx)

        # Structured log — entry
        log_ctx = OtelLogCtx()
        log_ctx.level = "INFO"
        log_ctx.message = f"AuthFacade.register start — username={ctx.req.username}"
        log_ctx.service_name = SERVICE_NAME
        log_ctx.aspect = ASPECT
        log_ctx.layer = "facade"
        log_ctx.operation = "register"
        self._otel.log(log_ctx)

        # TODO: implement registration flow with tasks
        result = RuntimeConstants.SUCCESS

        span_ctx.result_code = result
        self._otel.end_span(span_ctx)
        self._record_register_metric(result="success" if result == RuntimeConstants.SUCCESS else "failure")
        return result

    # ------------------------------------------------------------------ helpers

    def _record_login_metric(self, result: str) -> None:
        metric_ctx = OtelMetricCtx()
        metric_ctx.metric_name = "auth_login_total"
        metric_ctx.metric_type = "counter"
        metric_ctx.value = 1
        metric_ctx.service_name = SERVICE_NAME
        metric_ctx.aspect = ASPECT
        metric_ctx.operation = "login"
        metric_ctx.labels = {"result": result}
        self._otel.record_metric(metric_ctx)

    def _record_register_metric(self, result: str) -> None:
        metric_ctx = OtelMetricCtx()
        metric_ctx.metric_name = "auth_register_total"
        metric_ctx.metric_type = "counter"
        metric_ctx.value = 1
        metric_ctx.service_name = SERVICE_NAME
        metric_ctx.aspect = ASPECT
        metric_ctx.operation = "register"
        metric_ctx.labels = {"result": result}
        self._otel.record_metric(metric_ctx)
