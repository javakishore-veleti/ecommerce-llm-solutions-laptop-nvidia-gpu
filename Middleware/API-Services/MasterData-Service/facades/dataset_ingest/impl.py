from facades.dataset_ingest.interface import DatasetIngestFacade
from facades.dataset_ingest.tasks.upsert_batch import UpsertBatchTask
from facades.dataset_ingest.tasks.get_ingest_status import GetIngestStatusTask
from common.dtos.dataset_ingest_dto import DatasetIngestCtx
from common.otel.otel_factory import OtelFactory
from common.otel.otel_dtos import OtelSpanCtx, OtelMetricCtx, OtelLogCtx
from common.logger import get_logger

logger = get_logger("facades.dataset_ingest")

SERVICE_NAME = "MasterData-Service"
ASPECT = "dataset_ingest"


class DatasetIngestFacadeImpl(DatasetIngestFacade):

    def __init__(self):
        self._upsert_batch_task = UpsertBatchTask()
        self._get_ingest_status_task = GetIngestStatusTask()
        self._otel = OtelFactory().lookup()

    def ingest_batch(self, ctx: DatasetIngestCtx) -> int:
        span_ctx = OtelSpanCtx()
        span_ctx.span_name = "facade.dataset_ingest.ingest_batch"
        span_ctx.service_name = SERVICE_NAME
        span_ctx.layer = "facade"
        span_ctx.aspect = ASPECT
        span_ctx.operation = "ingest_batch"
        span_ctx.attributes = {
            "batch.size": len(ctx.req.rows),
            "file.name": ctx.req.file_name,
            "dataset.name": ctx.req.dataset_name,
        }
        self._otel.start_span(span_ctx)

        log_ctx = OtelLogCtx()
        log_ctx.level = "INFO"
        log_ctx.message = f"ingest_batch — dataset={ctx.req.dataset_name} rows={len(ctx.req.rows)}"
        log_ctx.service_name = SERVICE_NAME
        log_ctx.aspect = ASPECT
        log_ctx.layer = "facade"
        log_ctx.operation = "ingest_batch"
        self._otel.log(log_ctx)

        result = self._upsert_batch_task.execute(ctx)

        metric_ctx = OtelMetricCtx()
        metric_ctx.metric_name = "dataset_ingest_rows_upserted"
        metric_ctx.metric_type = "counter"
        metric_ctx.value = ctx.batch_resp.rows_upserted
        metric_ctx.service_name = SERVICE_NAME
        metric_ctx.aspect = ASPECT
        metric_ctx.operation = "ingest_batch"
        metric_ctx.labels = {"dataset": ctx.req.dataset_name}
        self._otel.record_metric(metric_ctx)

        metric_ctx2 = OtelMetricCtx()
        metric_ctx2.metric_name = "dataset_ingest_batches_total"
        metric_ctx2.metric_type = "counter"
        metric_ctx2.value = 1
        metric_ctx2.service_name = SERVICE_NAME
        metric_ctx2.aspect = ASPECT
        metric_ctx2.operation = "ingest_batch"
        metric_ctx2.labels = {"dataset": ctx.req.dataset_name}
        self._otel.record_metric(metric_ctx2)

        span_ctx.result_code = result
        if ctx.batch_resp.error_message:
            span_ctx.error_message = ctx.batch_resp.error_message
        self._otel.end_span(span_ctx)
        return result

    def get_ingest_status(self, ctx: DatasetIngestCtx) -> int:
        span_ctx = OtelSpanCtx()
        span_ctx.span_name = "facade.dataset_ingest.get_ingest_status"
        span_ctx.service_name = SERVICE_NAME
        span_ctx.layer = "facade"
        span_ctx.aspect = ASPECT
        span_ctx.operation = "get_ingest_status"
        self._otel.start_span(span_ctx)

        result = self._get_ingest_status_task.execute(ctx)

        span_ctx.result_code = result
        self._otel.end_span(span_ctx)
        return result
