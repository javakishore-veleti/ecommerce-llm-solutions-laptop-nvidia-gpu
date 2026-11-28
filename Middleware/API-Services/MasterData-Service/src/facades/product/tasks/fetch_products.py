from src.facades.product.tasks.interface import ProductTask
from src.common.dtos.product_dto import ProductCtx
from src.common.constants.runtime_constants import RuntimeConstants
from src.common.logger import get_logger
from src.dao.objects_factory import DaoObjectsFactory
from src.dao.product.interface import ProductDao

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
