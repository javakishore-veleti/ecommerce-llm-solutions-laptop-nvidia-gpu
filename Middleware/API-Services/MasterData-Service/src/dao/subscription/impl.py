from src.dao.subscription.interface import SubscriptionDao
from src.common.dtos.subscription_dto import SubscriptionCtx
from src.common.constants.runtime_constants import RuntimeConstants
from src.common.logger import get_logger

logger = get_logger("dao.subscription")


class SubscriptionDaoImpl(SubscriptionDao):

    def find_all_subscriptions(self, ctx: SubscriptionCtx) -> int:
        logger.info("SubscriptionDao.find_all_subscriptions")
        # TODO: query database for all active subscriptions
        return RuntimeConstants.SUCCESS

    def find_subscriptions_by_customer_type(self, ctx: SubscriptionCtx) -> int:
        logger.info("SubscriptionDao.find_subscriptions_by_customer_type — type=%s", ctx.req.customer_type)
        # TODO: query database filtered by customer_type
        return RuntimeConstants.SUCCESS

    def find_subscription_by_code(self, ctx: SubscriptionCtx) -> int:
        logger.info("SubscriptionDao.find_subscription_by_code — code=%s", ctx.req.subscription_code)
        # TODO: query database for subscription by code
        return RuntimeConstants.SUCCESS
