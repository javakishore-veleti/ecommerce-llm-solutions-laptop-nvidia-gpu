from src.facades.product.tasks.interface import ProductTask
from src.common.dtos.product_dto import ProductCtx
from src.common.constants.runtime_constants import RuntimeConstants
from src.common.logger import get_logger
from src.dao.objects_factory import DaoObjectsFactory
from src.dao.product.interface import ProductDao

logger = get_logger("tasks.fetch_product_detail")


class FetchProductDetailTask(ProductTask):

    def __init__(self):
        self._product_dao: ProductDao = DaoObjectsFactory().lookup(ProductDao)

    def execute(self, ctx: ProductCtx) -> int:
        logger.info("FetchProductDetailTask — start — code=%s", ctx.req.product_code)
        result = self._product_dao.find_product_by_code(ctx)
        if result != RuntimeConstants.SUCCESS:
            logger.warning("FetchProductDetailTask — product not found — code=%s", ctx.req.product_code)
            ctx.resp.error_message = "Product not found"
            return RuntimeConstants.FAILURE
        logger.info("FetchProductDetailTask — end — SUCCESS")
        return RuntimeConstants.SUCCESS
