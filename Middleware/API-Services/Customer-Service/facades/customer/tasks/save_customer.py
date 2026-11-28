from facades.customer.tasks.interface import CustomerCrudTask
from common.dtos.customer_dto import CustomerCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger
from dao.objects_factory import DaoObjectsFactory
from dao.customer.interface import CustomerDao

logger = get_logger("tasks.save_customer")


class SaveCustomerTask(CustomerCrudTask):

    def __init__(self):
        self._customer_dao: CustomerDao = DaoObjectsFactory().lookup(CustomerDao)

    def execute(self, ctx: CustomerCtx) -> int:
        logger.info("SaveCustomerTask — start — username=%s", ctx.req.username)
        result = self._customer_dao.save_customer(ctx)
        if result != RuntimeConstants.SUCCESS:
            logger.warning("SaveCustomerTask — failed — username=%s", ctx.req.username)
            ctx.resp.error_message = "Failed to create customer"
            return RuntimeConstants.FAILURE
        logger.info("SaveCustomerTask — end — SUCCESS")
        return RuntimeConstants.SUCCESS
