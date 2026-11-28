from facades.customer.tasks.interface import CustomerCrudTask
from common.dtos.customer_dto import CustomerCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger
from dao.objects_factory import DaoObjectsFactory
from dao.customer.interface import CustomerDao

logger = get_logger("tasks.fetch_customer_subscriptions")


class FetchCustomerSubscriptionsTask(CustomerCrudTask):

    def __init__(self):
        self._customer_dao: CustomerDao = DaoObjectsFactory().lookup(CustomerDao)

    def execute(self, ctx: CustomerCtx) -> int:
        logger.info("FetchCustomerSubscriptionsTask — start — customer_id=%s", ctx.resp.customer_id)
        result = self._customer_dao.find_customer_subscriptions(ctx)
        if result != RuntimeConstants.SUCCESS:
            logger.warning("FetchCustomerSubscriptionsTask — failed for customer_id=%s", ctx.resp.customer_id)
            return RuntimeConstants.FAILURE
        logger.info("FetchCustomerSubscriptionsTask — end — SUCCESS")
        return RuntimeConstants.SUCCESS
