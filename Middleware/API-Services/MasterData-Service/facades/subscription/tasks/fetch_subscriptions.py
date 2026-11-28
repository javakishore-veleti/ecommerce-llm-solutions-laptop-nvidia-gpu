from facades.subscription.tasks.interface import SubscriptionTask
from common.dtos.subscription_dto import SubscriptionCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger
from dao.objects_factory import DaoObjectsFactory
from dao.subscription.interface import SubscriptionDao

logger = get_logger("tasks.fetch_subscriptions")


class FetchSubscriptionsTask(SubscriptionTask):

    def __init__(self):
        self._subscription_dao: SubscriptionDao = DaoObjectsFactory().lookup(SubscriptionDao)

    def execute(self, ctx: SubscriptionCtx) -> int:
        logger.info("FetchSubscriptionsTask — start")
        if ctx.req.customer_type:
            result = self._subscription_dao.find_subscriptions_by_customer_type(ctx)
        else:
            result = self._subscription_dao.find_all_subscriptions(ctx)
        if result != RuntimeConstants.SUCCESS:
            logger.warning("FetchSubscriptionsTask — DAO returned %d", result)
            ctx.list_resp.error_message = "Failed to fetch subscriptions"
            return RuntimeConstants.FAILURE
        logger.info("FetchSubscriptionsTask — end — SUCCESS")
        return RuntimeConstants.SUCCESS
