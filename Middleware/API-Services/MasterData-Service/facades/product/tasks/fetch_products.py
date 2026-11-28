from facades.product.tasks.interface import ProductTask
from common.dtos.product_dto import ProductCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger
from dao.objects_factory import DaoObjectsFactory
from dao.product.interface import ProductDao

logger = get_logger("tasks.fetch_products")


class FetchProductsTask(ProductTask):

    def __init__(self):
        self._product_dao: ProductDao = DaoObjectsFactory().lookup(ProductDao)

    def execute(self, ctx: ProductCtx) -> int:
        logger.info("FetchProductsTask — start")
        result = self._product_dao.find_all_products(ctx)
        if result != RuntimeConstants.SUCCESS:
            logger.warning("FetchProductsTask — DAO returned %d", result)
            ctx.list_resp.error_message = "Failed to fetch products"
            return RuntimeConstants.FAILURE
        logger.info("FetchProductsTask — end — SUCCESS")
        return RuntimeConstants.SUCCESS
