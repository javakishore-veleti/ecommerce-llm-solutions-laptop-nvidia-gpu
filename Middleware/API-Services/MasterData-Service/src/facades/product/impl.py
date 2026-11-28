from src.facades.product.interface import ProductFacade
from src.facades.product.tasks.fetch_products import FetchProductsTask
from src.facades.product.tasks.fetch_product_detail import FetchProductDetailTask
from src.facades.product.tasks.fetch_bundle_items import FetchBundleItemsTask
from src.common.dtos.product_dto import ProductCtx
from src.common.constants.runtime_constants import RuntimeConstants
from src.common.logger import get_logger

logger = get_logger("facades.product")


class ProductFacadeImpl(ProductFacade):

    def __init__(self):
        self._fetch_products_task = FetchProductsTask()
        self._fetch_product_detail_task = FetchProductDetailTask()
        self._fetch_bundle_items_task = FetchBundleItemsTask()

    def get_all_products(self, ctx: ProductCtx) -> int:
        logger.info("ProductFacade.get_all_products — start")
        result = self._fetch_products_task.execute(ctx)
        logger.info("ProductFacade.get_all_products — end — result=%d", result)
        return result

    def get_product_by_code(self, ctx: ProductCtx) -> int:
        logger.info("ProductFacade.get_product_by_code — start — code=%s", ctx.req.product_code)

        logger.debug("Running FetchProductDetailTask")
        result = self._fetch_product_detail_task.execute(ctx)
        if result != RuntimeConstants.SUCCESS:
            return result

        logger.debug("Running FetchBundleItemsTask")
        result = self._fetch_bundle_items_task.execute(ctx)
        if result == RuntimeConstants.SKIP_NEXT_TASK:
            return RuntimeConstants.SUCCESS
        if result != RuntimeConstants.SUCCESS:
            return result

        logger.info("ProductFacade.get_product_by_code — end — SUCCESS")
        return RuntimeConstants.SUCCESS
