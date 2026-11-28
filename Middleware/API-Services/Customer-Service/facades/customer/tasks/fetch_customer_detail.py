from facades.customer.tasks.interface import CustomerCrudTask
from common.dtos.customer_dto import CustomerCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger
from dao.objects_factory import DaoObjectsFactory
from dao.customer.interface import CustomerDao

logger = get_logger("tasks.fetch_customer_detail")


class FetchCustomerDetailTask(CustomerCrudTask):

    def __init__(self):
        self._customer_dao: CustomerDao = DaoObjectsFactory().lookup(CustomerDao)

    def execute(self, ctx: CustomerCtx) -> int:
        logger.info("FetchCustomerDetailTask — start — customer_id=%s", ctx.req.customer_id)
        result = self._customer_dao.find_customer_by_id(ctx)
        if result != RuntimeConstants.SUCCESS:
            logger.warning("FetchCustomerDetailTask — customer not found — id=%s", ctx.req.customer_id)
            ctx.resp.error_message = "Customer not found"
            return RuntimeConstants.FAILURE
        logger.info("FetchCustomerDetailTask — end — SUCCESS")
        return RuntimeConstants.SUCCESS
