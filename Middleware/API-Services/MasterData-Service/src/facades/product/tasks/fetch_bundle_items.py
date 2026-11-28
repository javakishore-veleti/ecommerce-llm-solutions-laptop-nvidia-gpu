from src.facades.product.tasks.interface import ProductTask
from src.common.dtos.product_dto import ProductCtx
from src.common.constants.runtime_constants import RuntimeConstants
from src.common.logger import get_logger
from src.dao.objects_factory import DaoObjectsFactory
from src.dao.product.interface import ProductDao

logger = get_logger("tasks.fetch_bundle_items")


class FetchBundleItemsTask(ProductTask):

    def __init__(self):
        self._product_dao: ProductDao = DaoObjectsFactory().lookup(ProductDao)

    def execute(self, ctx: ProductCtx) -> int:
        if ctx.resp.product_level != "Bundled":
            logger.info("FetchBundleItemsTask — skipping — product_level=%s", ctx.resp.product_level)
            return RuntimeConstants.SKIP_NEXT_TASK

        logger.info("FetchBundleItemsTask — start — product_id=%s", ctx.resp.product_id)
        result = self._product_dao.find_bundle_items(ctx)
        if result != RuntimeConstants.SUCCESS:
            logger.warning("FetchBundleItemsTask — failed to fetch bundle items")
            ctx.resp.error_message = "Failed to fetch bundle items"
            return RuntimeConstants.FAILURE
        logger.info("FetchBundleItemsTask — end — SUCCESS")
        return RuntimeConstants.SUCCESS
