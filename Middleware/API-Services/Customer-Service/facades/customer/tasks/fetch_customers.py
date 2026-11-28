from facades.customer.tasks.interface import CustomerCrudTask
from common.dtos.customer_dto import CustomerCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger
from dao.objects_factory import DaoObjectsFactory
from dao.customer.interface import CustomerDao

logger = get_logger("tasks.fetch_customers")


class FetchCustomersTask(CustomerCrudTask):

    def __init__(self):
        self._customer_dao: CustomerDao = DaoObjectsFactory().lookup(CustomerDao)

    def execute(self, ctx: CustomerCtx) -> int:
        logger.info("FetchCustomersTask — start")
        result = self._customer_dao.find_all_customers(ctx)
        if result != RuntimeConstants.SUCCESS:
            logger.warning("FetchCustomersTask — DAO returned %d", result)
            ctx.list_resp.error_message = "Failed to fetch customers"
            return RuntimeConstants.FAILURE
        logger.info("FetchCustomersTask — end — SUCCESS")
        return RuntimeConstants.SUCCESS
