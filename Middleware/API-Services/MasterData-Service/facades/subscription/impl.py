from facades.subscription.interface import SubscriptionFacade
from facades.subscription.tasks.fetch_subscriptions import FetchSubscriptionsTask
from common.dtos.subscription_dto import SubscriptionCtx
from common.constants.runtime_constants import RuntimeConstants
from common.otel.otel_factory import OtelFactory
from common.otel.otel_dtos import OtelSpanCtx, OtelMetricCtx
from common.logger import get_logger

logger = get_logger("facades.subscription")

SERVICE_NAME = "MasterData-Service"
ASPECT = "subscription"


class SubscriptionFacadeImpl(SubscriptionFacade):

    def __init__(self):
        self._fetch_subscriptions_task = FetchSubscriptionsTask()
        self._otel = OtelFactory().lookup()

    def get_all_subscriptions(self, ctx: SubscriptionCtx) -> int:
        span_ctx = OtelSpanCtx()
        span_ctx.span_name = "facade.subscription.get_all_subscriptions"
        span_ctx.service_name = SERVICE_NAME
        span_ctx.layer = "facade"
        span_ctx.aspect = ASPECT
        span_ctx.operation = "get_all_subscriptions"
        self._otel.start_span(span_ctx)

        result = self._fetch_subscriptions_task.execute(ctx)

        metric_ctx = OtelMetricCtx()
        metric_ctx.metric_name = "subscription_queries_total"
        metric_ctx.metric_type = "counter"
        metric_ctx.value = 1
        metric_ctx.service_name = SERVICE_NAME
        metric_ctx.aspect = ASPECT
        metric_ctx.operation = "get_all_subscriptions"
        self._otel.record_metric(metric_ctx)

        span_ctx.result_code = result
        self._otel.end_span(span_ctx)
        return result

    def get_subscriptions_by_customer_type(self, ctx: SubscriptionCtx) -> int:
        span_ctx = OtelSpanCtx()
        span_ctx.span_name = "facade.subscription.get_by_customer_type"
        span_ctx.service_name = SERVICE_NAME
        span_ctx.layer = "facade"
        span_ctx.aspect = ASPECT
        span_ctx.operation = "get_by_customer_type"
        span_ctx.attributes = {"customer.type": ctx.req.customer_type or ""}
        self._otel.start_span(span_ctx)

        result = self._fetch_subscriptions_task.execute(ctx)

        span_ctx.result_code = result
        self._otel.end_span(span_ctx)
        return result

    def get_subscription_by_code(self, ctx: SubscriptionCtx) -> int:
        span_ctx = OtelSpanCtx()
        span_ctx.span_name = "facade.subscription.get_by_code"
        span_ctx.service_name = SERVICE_NAME
        span_ctx.layer = "facade"
        span_ctx.aspect = ASPECT
        span_ctx.operation = "get_by_code"
        span_ctx.attributes = {"subscription.code": ctx.req.subscription_code or ""}
        self._otel.start_span(span_ctx)

        # TODO: implement with dedicated task
        result = RuntimeConstants.SUCCESS

        span_ctx.result_code = result
        self._otel.end_span(span_ctx)
        return result
