from facades.customer.interface import CustomerFacade
from facades.customer.tasks.fetch_customers import FetchCustomersTask
from facades.customer.tasks.fetch_customer_detail import FetchCustomerDetailTask
from facades.customer.tasks.fetch_customer_subscriptions import FetchCustomerSubscriptionsTask
from facades.customer.tasks.save_customer import SaveCustomerTask
from common.dtos.customer_dto import CustomerCtx
from common.constants.runtime_constants import RuntimeConstants
from common.logger import get_logger
from common.otel.otel_factory import OtelFactory
from common.otel.otel_dtos import OtelSpanCtx, OtelMetricCtx, OtelLogCtx

logger = get_logger("facades.customer")

SERVICE_NAME = "Customer-Service"
ASPECT = "customer"


class CustomerFacadeImpl(CustomerFacade):

    def __init__(self):
        self._fetch_customers_task = FetchCustomersTask()
        self._fetch_customer_detail_task = FetchCustomerDetailTask()
        self._fetch_customer_subscriptions_task = FetchCustomerSubscriptionsTask()
        self._save_customer_task = SaveCustomerTask()
        self._otel = OtelFactory().lookup()

    def get_all_customers(self, ctx: CustomerCtx) -> int:
        # --- span start ---
        span_ctx = OtelSpanCtx()
        span_ctx.span_name = "customer.get_all_customers"
        span_ctx.service_name = SERVICE_NAME
        span_ctx.layer = "facade"
        span_ctx.aspect = ASPECT
        span_ctx.operation = "get_all_customers"
        self._otel.start_span(span_ctx)

        # --- structured log ---
        log_ctx = OtelLogCtx()
        log_ctx.level = "INFO"
        log_ctx.message = "CustomerFacade.get_all_customers — start"
        log_ctx.service_name = SERVICE_NAME
        log_ctx.aspect = ASPECT
        log_ctx.layer = "facade"
        log_ctx.operation = "get_all_customers"
        self._otel.log(log_ctx)

        logger.info("CustomerFacade.get_all_customers — start")
        result = self._fetch_customers_task.execute(ctx)
        logger.info("CustomerFacade.get_all_customers — end — result=%d", result)

        # --- metric ---
        metric_ctx = OtelMetricCtx()
        metric_ctx.metric_name = "customer_queries_total"
        metric_ctx.metric_type = "counter"
        metric_ctx.value = 1
        metric_ctx.service_name = SERVICE_NAME
        metric_ctx.aspect = ASPECT
        metric_ctx.operation = "get_all_customers"
        metric_ctx.labels = {"result": str(result)}
        self._otel.record_metric(metric_ctx)

        # --- span end ---
        span_ctx.result_code = result
        self._otel.end_span(span_ctx)

        return result

    def get_customer_by_id(self, ctx: CustomerCtx) -> int:
        # --- span start ---
        span_ctx = OtelSpanCtx()
        span_ctx.span_name = "customer.get_customer_by_id"
        span_ctx.service_name = SERVICE_NAME
        span_ctx.layer = "facade"
        span_ctx.aspect = ASPECT
        span_ctx.operation = "get_customer_by_id"
        span_ctx.attributes = {"customer.id": str(ctx.req.customer_id)}
        self._otel.start_span(span_ctx)

        # --- structured log ---
        log_ctx = OtelLogCtx()
        log_ctx.level = "INFO"
        log_ctx.message = f"CustomerFacade.get_customer_by_id — start — id={ctx.req.customer_id}"
        log_ctx.service_name = SERVICE_NAME
        log_ctx.aspect = ASPECT
        log_ctx.layer = "facade"
        log_ctx.operation = "get_customer_by_id"
        log_ctx.extra = {"customer_id": str(ctx.req.customer_id)}
        self._otel.log(log_ctx)

        logger.info("CustomerFacade.get_customer_by_id — start — id=%s", ctx.req.customer_id)

        logger.debug("Running FetchCustomerDetailTask")
        result = self._fetch_customer_detail_task.execute(ctx)
        if result != RuntimeConstants.SUCCESS:
            span_ctx.result_code = result
            span_ctx.error_message = f"FetchCustomerDetailTask failed — result={result}"
            self._otel.end_span(span_ctx)
            return result

        logger.debug("Running FetchCustomerSubscriptionsTask")
        result = self._fetch_customer_subscriptions_task.execute(ctx)
        if result != RuntimeConstants.SUCCESS:
            span_ctx.result_code = result
            span_ctx.error_message = f"FetchCustomerSubscriptionsTask failed — result={result}"
            self._otel.end_span(span_ctx)
            return result

        logger.info("CustomerFacade.get_customer_by_id — end — SUCCESS")

        # --- metric ---
        metric_ctx = OtelMetricCtx()
        metric_ctx.metric_name = "customer_queries_total"
        metric_ctx.metric_type = "counter"
        metric_ctx.value = 1
        metric_ctx.service_name = SERVICE_NAME
        metric_ctx.aspect = ASPECT
        metric_ctx.operation = "get_customer_by_id"
        metric_ctx.labels = {"result": str(RuntimeConstants.SUCCESS)}
        self._otel.record_metric(metric_ctx)

        # --- span end ---
        span_ctx.result_code = RuntimeConstants.SUCCESS
        self._otel.end_span(span_ctx)

        return RuntimeConstants.SUCCESS

    def create_customer(self, ctx: CustomerCtx) -> int:
        # --- span start ---
        span_ctx = OtelSpanCtx()
        span_ctx.span_name = "customer.create_customer"
        span_ctx.service_name = SERVICE_NAME
        span_ctx.layer = "facade"
        span_ctx.aspect = ASPECT
        span_ctx.operation = "create_customer"
        span_ctx.attributes = {"customer.username": str(ctx.req.username)}
        self._otel.start_span(span_ctx)

        # --- structured log ---
        log_ctx = OtelLogCtx()
        log_ctx.level = "INFO"
        log_ctx.message = f"CustomerFacade.create_customer — start — username={ctx.req.username}"
        log_ctx.service_name = SERVICE_NAME
        log_ctx.aspect = ASPECT
        log_ctx.layer = "facade"
        log_ctx.operation = "create_customer"
        log_ctx.extra = {"username": str(ctx.req.username)}
        self._otel.log(log_ctx)

        logger.info("CustomerFacade.create_customer — start — username=%s", ctx.req.username)
        result = self._save_customer_task.execute(ctx)
        logger.info("CustomerFacade.create_customer — end — result=%d", result)

        # --- metric ---
        metric_ctx = OtelMetricCtx()
        metric_ctx.metric_name = "customer_created_total"
        metric_ctx.metric_type = "counter"
        metric_ctx.value = 1
        metric_ctx.service_name = SERVICE_NAME
        metric_ctx.aspect = ASPECT
        metric_ctx.operation = "create_customer"
        metric_ctx.labels = {"result": str(result)}
        self._otel.record_metric(metric_ctx)

        # --- span end ---
        span_ctx.result_code = result
        if result != RuntimeConstants.SUCCESS:
            span_ctx.error_message = f"SaveCustomerTask failed — result={result}"
        self._otel.end_span(span_ctx)

        return result
