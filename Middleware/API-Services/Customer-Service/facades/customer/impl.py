from facades.customer.interface import CustomerFacade
from facades.customer.tasks.fetch_customers import FetchCustomersTask
from facades.customer.tasks.fetch_customer_detail import FetchCustomerDetailTask
from facades.customer.tasks.fetch_customer_subscriptions import FetchCustomerSubscriptionsTask
from facades.customer.tasks.save_customer import SaveCustomerTask
from common.dtos.customer_dto import CustomerCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger

logger = get_logger("facades.customer")


class CustomerFacadeImpl(CustomerFacade):

    def __init__(self):
        self._fetch_customers_task = FetchCustomersTask()
        self._fetch_customer_detail_task = FetchCustomerDetailTask()
        self._fetch_customer_subscriptions_task = FetchCustomerSubscriptionsTask()
        self._save_customer_task = SaveCustomerTask()

    def get_all_customers(self, ctx: CustomerCtx) -> int:
        logger.info("CustomerFacade.get_all_customers — start")
        result = self._fetch_customers_task.execute(ctx)
        logger.info("CustomerFacade.get_all_customers — end — result=%d", result)
        return result

    def get_customer_by_id(self, ctx: CustomerCtx) -> int:
        logger.info("CustomerFacade.get_customer_by_id — start — id=%s", ctx.req.customer_id)

        logger.debug("Running FetchCustomerDetailTask")
        result = self._fetch_customer_detail_task.execute(ctx)
        if result != RuntimeConstants.SUCCESS:
            return result

        logger.debug("Running FetchCustomerSubscriptionsTask")
        result = self._fetch_customer_subscriptions_task.execute(ctx)
        if result != RuntimeConstants.SUCCESS:
            return result

        logger.info("CustomerFacade.get_customer_by_id — end — SUCCESS")
        return RuntimeConstants.SUCCESS

    def create_customer(self, ctx: CustomerCtx) -> int:
        logger.info("CustomerFacade.create_customer — start — username=%s", ctx.req.username)
        result = self._save_customer_task.execute(ctx)
        logger.info("CustomerFacade.create_customer — end — result=%d", result)
        return result
