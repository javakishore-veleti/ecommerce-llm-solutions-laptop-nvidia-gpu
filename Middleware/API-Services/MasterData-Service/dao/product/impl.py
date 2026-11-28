from dao.product.interface import ProductDao
from common.dtos.product_dto import ProductCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger

logger = get_logger("dao.product")


class ProductDaoImpl(ProductDao):

    def find_all_products(self, ctx: ProductCtx) -> int:
        logger.info("ProductDao.find_all_products")
        # TODO: query database for all active products
        return RuntimeConstants.SUCCESS

    def find_product_by_code(self, ctx: ProductCtx) -> int:
        logger.info("ProductDao.find_product_by_code — code=%s", ctx.req.product_code)
        # TODO: query database for product by code
        return RuntimeConstants.SUCCESS

    def find_bundle_items(self, ctx: ProductCtx) -> int:
        logger.info("ProductDao.find_bundle_items — product_id=%s", ctx.resp.product_id)
        # TODO: query product_bundles table for bundle items
        return RuntimeConstants.SUCCESS
