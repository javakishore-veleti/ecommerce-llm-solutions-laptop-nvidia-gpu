from facades.product.interface import ProductFacade
from facades.product.tasks.fetch_products import FetchProductsTask
from facades.product.tasks.fetch_product_detail import FetchProductDetailTask
from facades.product.tasks.fetch_bundle_items import FetchBundleItemsTask
from common.dtos.product_dto import ProductCtx
from common.constants.runtime_constants import RuntimeConstants
from common.otel.otel_factory import OtelFactory
from common.otel.otel_dtos import OtelSpanCtx, OtelMetricCtx
from common.logger import get_logger

logger = get_logger("facades.product")

SERVICE_NAME = "MasterData-Service"
ASPECT = "product"


class ProductFacadeImpl(ProductFacade):

    def __init__(self):
        self._fetch_products_task = FetchProductsTask()
        self._fetch_product_detail_task = FetchProductDetailTask()
        self._fetch_bundle_items_task = FetchBundleItemsTask()
        self._otel = OtelFactory().lookup()

    def get_all_products(self, ctx: ProductCtx) -> int:
        span_ctx = OtelSpanCtx()
        span_ctx.span_name = "facade.product.get_all_products"
        span_ctx.service_name = SERVICE_NAME
        span_ctx.layer = "facade"
        span_ctx.aspect = ASPECT
        span_ctx.operation = "get_all_products"
        self._otel.start_span(span_ctx)

        result = self._fetch_products_task.execute(ctx)

        metric_ctx = OtelMetricCtx()
        metric_ctx.metric_name = "product_queries_total"
        metric_ctx.metric_type = "counter"
        metric_ctx.value = 1
        metric_ctx.service_name = SERVICE_NAME
        metric_ctx.aspect = ASPECT
        metric_ctx.operation = "get_all_products"
        self._otel.record_metric(metric_ctx)

        span_ctx.result_code = result
        self._otel.end_span(span_ctx)
        return result

    def get_product_by_code(self, ctx: ProductCtx) -> int:
        span_ctx = OtelSpanCtx()
        span_ctx.span_name = "facade.product.get_product_by_code"
        span_ctx.service_name = SERVICE_NAME
        span_ctx.layer = "facade"
        span_ctx.aspect = ASPECT
        span_ctx.operation = "get_product_by_code"
        span_ctx.attributes = {"product.code": ctx.req.product_code or ""}
        self._otel.start_span(span_ctx)

        result = self._fetch_product_detail_task.execute(ctx)
        if result != RuntimeConstants.SUCCESS:
            span_ctx.result_code = result
            self._otel.end_span(span_ctx)
            return result

        result = self._fetch_bundle_items_task.execute(ctx)
        if result == RuntimeConstants.SKIP_NEXT_TASK:
            result = RuntimeConstants.SUCCESS

        span_ctx.result_code = result
        self._otel.end_span(span_ctx)
        return result
