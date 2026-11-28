from dao.customer.interface import CustomerDao
from common.dtos.customer_dto import CustomerCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger

logger = get_logger("dao.customer")


class CustomerDaoImpl(CustomerDao):

    def find_all_customers(self, ctx: CustomerCtx) -> int:
        logger.info("CustomerDao.find_all_customers")
        # TODO: query database for all customers
        return RuntimeConstants.SUCCESS

    def find_customer_by_id(self, ctx: CustomerCtx) -> int:
        logger.info("CustomerDao.find_customer_by_id — id=%s", ctx.req.customer_id)
        # TODO: query database by customer_id
        return RuntimeConstants.SUCCESS

    def find_customer_by_username(self, ctx: CustomerCtx) -> int:
        logger.info("CustomerDao.find_customer_by_username — username=%s", ctx.req.username)
        # TODO: query database by username
        return RuntimeConstants.SUCCESS

    def save_customer(self, ctx: CustomerCtx) -> int:
        logger.info("CustomerDao.save_customer — username=%s", ctx.req.username)
        # TODO: insert customer into database
        return RuntimeConstants.SUCCESS

    def find_customer_subscriptions(self, ctx: CustomerCtx) -> int:
        logger.info("CustomerDao.find_customer_subscriptions — customer_id=%s", ctx.resp.customer_id)
        # TODO: query customer_subscriptions table
        return RuntimeConstants.SUCCESS
