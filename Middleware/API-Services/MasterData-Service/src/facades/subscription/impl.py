from src.facades.subscription.interface import SubscriptionFacade
from src.facades.subscription.tasks.fetch_subscriptions import FetchSubscriptionsTask
from src.common.dtos.subscription_dto import SubscriptionCtx
from src.common.constants.runtime_constants import RuntimeConstants
from src.common.logger import get_logger

logger = get_logger("facades.subscription")


class SubscriptionFacadeImpl(SubscriptionFacade):

    def __init__(self):
        self._fetch_subscriptions_task = FetchSubscriptionsTask()

    def get_all_subscriptions(self, ctx: SubscriptionCtx) -> int:
        logger.info("SubscriptionFacade.get_all_subscriptions — start")
        result = self._fetch_subscriptions_task.execute(ctx)
        logger.info("SubscriptionFacade.get_all_subscriptions — end — result=%d", result)
        return result

    def get_subscriptions_by_customer_type(self, ctx: SubscriptionCtx) -> int:
        logger.info("SubscriptionFacade.get_subscriptions_by_customer_type — start — type=%s", ctx.req.customer_type)
        result = self._fetch_subscriptions_task.execute(ctx)
        logger.info("SubscriptionFacade.get_subscriptions_by_customer_type — end — result=%d", result)
        return result

    def get_subscription_by_code(self, ctx: SubscriptionCtx) -> int:
        logger.info("SubscriptionFacade.get_subscription_by_code — start — code=%s", ctx.req.subscription_code)
        # TODO: implement with dedicated task
        return RuntimeConstants.SUCCESS
