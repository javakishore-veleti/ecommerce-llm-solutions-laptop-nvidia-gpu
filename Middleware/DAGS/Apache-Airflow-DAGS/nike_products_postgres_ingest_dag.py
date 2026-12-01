"""DAG #2 — Ingest Nike Products 66K CSV into PostgreSQL via MasterData API.

Reads the CSV from the container volume mount, sends batches to
MasterData-Service POST /datasets/nike_products_66k/ingest-batch,
which UPSERTs rows using (gtin, country_code) composite key.
Supports resume — reads progress from MasterData API to skip already-imported rows.
"""
import csv
import json
import logging
import os
from datetime import datetime, timedelta

import requests
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.sensors.external_task import ExternalTaskSensor
from airflow.models import Variable

from common.dag_task_utils import non_fatal_task
from common.wf_exec_log_client import log_wf_start, log_wf_complete
from common.dataset_phase_client import update_dataset_phase

logger = logging.getLogger(__name__)

DAG_ID = "nike_products_66k_02_postgres_ingest_dag"
DATASET_NAME = "nike_products_66k"
DATAZONE_TYPE = "raw_data_persist"
DATASET_CATEGORY = "Nike Products"
DATASET_SUB_CATEGORY = "Nike Products 66K"

MASTERDATA_SERVICE_URL = None  # resolved at runtime from Variable

default_args = {
    "owner": "ecommerce-llm",
    "depends_on_past": False,
    "email_on_failure": False,
    "email_on_retry": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=2),
}


def _get_masterdata_url():
    global MASTERDATA_SERVICE_URL
    if MASTERDATA_SERVICE_URL is None:
        MASTERDATA_SERVICE_URL = Variable.get(
            "MASTERDATA_SERVICE_URL",
            default_var=os.getenv("MASTERDATA_SERVICE_URL", "http://host.docker.internal:8003"),
        )
    return MASTERDATA_SERVICE_URL


@non_fatal_task
def task_log_wf_start(**context):
    """Log workflow start to Workflows-Service and update dataset phase to in_progress."""
    conf = context.get("dag_run", {}).conf or {} if hasattr(context.get("dag_run", {}), "conf") else {}
    endpoint_id = conf.get("endpoint_id")
    update_dataset_phase(DATASET_NAME, DATAZONE_TYPE, "in_progress", endpoint_id=endpoint_id)
    log_id = log_wf_start(
        wf_id=DAG_ID,
        wf_engine="airflow",
        dataset_category=DATASET_CATEGORY,
        dataset_sub_category=DATASET_SUB_CATEGORY,
        purpose="ingest_nike_products_66k_postgres",
    )
    context["ti"].xcom_push(key="wf_exec_log_id", value=log_id)
    return log_id


@non_fatal_task
def task_resolve_csv_path(**context):
    """Resolve the CSV path from Airflow Variables or DAG #1 output."""
    csv_path = Variable.get("NIKE_DATASET_CSV_PATH_NIKE_PRODUCTS_66K_AIRFLOW_DOCKER_CONTAINER", default_var=
        "/opt/airflow/data/datasets/NikeProducts/nike_products_66k/nike_sample_sizes_2026-11-13.csv"
    )
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"Nike CSV not found at {csv_path}")
    logger.info("CSV path resolved: %s", csv_path)
    context["ti"].xcom_push(key="csv_path", value=csv_path)
    return csv_path


@non_fatal_task
def task_get_ingest_status(**context):
    """Get current ingest progress from MasterData API to know where to resume."""
    url = _get_masterdata_url()
    resp = requests.get(f"{url}/datasets/nike_products_66k/ingest-status", timeout=10)
    if resp.status_code == 200:
        status = resp.json()
        logger.info("Ingest status: %s", json.dumps(status))
        context["ti"].xcom_push(key="ingest_status", value=status)
        return status
    elif resp.status_code == 404:
        logger.info("No ingest status found — starting from beginning")
        context["ti"].xcom_push(key="ingest_status", value={"status": "never_started", "last_csv_row_number": 0, "batch_size": 100})
        return None
    else:
        raise RuntimeError(f"MasterData ingest-status failed: {resp.status_code} {resp.text}")


@non_fatal_task
def task_ingest_via_api(**context):
    """Read CSV and send batches to MasterData POST /datasets/nike_products_66k/ingest-batch."""
    csv_path = context["ti"].xcom_pull(task_ids="resolve_csv_path", key="csv_path")
    if not csv_path:
        raise ValueError("CSV path not available from resolve_csv_path task")

    ingest_status = context["ti"].xcom_pull(task_ids="get_ingest_status", key="ingest_status") or {}
    start_row = ingest_status.get("last_csv_row_number", 0)
    batch_size = ingest_status.get("batch_size", 100)
    file_name = os.path.basename(csv_path)
    url = _get_masterdata_url()

    # Count total rows in CSV
    with open(csv_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        total_rows = sum(1 for _ in reader)

    logger.info("CSV has %d total rows, resuming from row %d, batch_size=%d", total_rows, start_row, batch_size)

    # If already completed for this file, skip
    completed_files = ingest_status.get("completed_files", [])
    if file_name in completed_files:
        logger.info("File %s already fully ingested — skipping", file_name)
        context["ti"].xcom_push(key="rows_ingested", value=0)
        context["ti"].xcom_push(key="batches_sent", value=0)
        return 0

    rows_ingested = 0
    batches_sent = 0
    current_row = 0

    with open(csv_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        batch = []

        for row in reader:
            current_row += 1

            # Skip already-imported rows
            if current_row <= start_row:
                continue

            batch.append({
                "style_color": row.get("style_color", ""),
                "product_name": row.get("product_name", ""),
                "country_code": row.get("country_code", ""),
                "country_name": row.get("country_name", ""),
                "gtin": row.get("gtin", ""),
                "product_size": row.get("nike_size", ""),
                "stock_level": row.get("stock_level", ""),
                "price": float(row["price"]) if row.get("price") else None,
                "currency": row.get("currency", ""),
                "url": row.get("url", ""),
                "scraped_at": row.get("scraped_at") or None,
            })

            if len(batch) >= batch_size:
                csv_row_offset = current_row - len(batch)
                _send_batch(url, batch, file_name, csv_row_offset, total_rows)
                rows_ingested += len(batch)
                batches_sent += 1
                logger.info("Batch %d sent — rows %d-%d of %d", batches_sent, csv_row_offset + 1, current_row, total_rows)
                batch = []

        # Send remaining rows
        if batch:
            csv_row_offset = current_row - len(batch)
            _send_batch(url, batch, file_name, csv_row_offset, total_rows)
            rows_ingested += len(batch)
            batches_sent += 1
            logger.info("Final batch %d sent — rows %d-%d of %d", batches_sent, csv_row_offset + 1, current_row, total_rows)

    logger.info("Ingest complete — %d rows ingested in %d batches", rows_ingested, batches_sent)
    context["ti"].xcom_push(key="rows_ingested", value=rows_ingested)
    context["ti"].xcom_push(key="batches_sent", value=batches_sent)
    return rows_ingested


def _send_batch(url, batch, file_name, csv_row_offset, total_rows):
    """POST a batch of rows to MasterData ingest-batch endpoint."""
    payload = {
        "dataset_name": "nike_products_66k",
        "rows": batch,
        "file_name": file_name,
        "csv_row_offset": csv_row_offset,
        "total_rows_in_file": total_rows,
    }
    resp = requests.post(
        f"{url}/datasets/nike_products_66k/ingest-batch",
        json=payload,
        timeout=60,
    )
    if resp.status_code != 200:
        raise RuntimeError(f"MasterData ingest-batch failed: {resp.status_code} {resp.text}")
    return resp.json()


@non_fatal_task
def task_log_wf_complete(**context):
    """Log workflow completion to Workflows-Service and update dataset phase to completed."""
    log_id = context["ti"].xcom_pull(task_ids="log_wf_start", key="wf_exec_log_id")
    rows_ingested = context["ti"].xcom_pull(task_ids="ingest_via_api", key="rows_ingested")
    batches_sent = context["ti"].xcom_pull(task_ids="ingest_via_api", key="batches_sent")
    log_wf_complete(
        log_id=log_id,
        final_status="completed",
        runtime_data={"rows_ingested": rows_ingested, "batches_sent": batches_sent},
    )
    conf = context.get("dag_run", {}).conf or {} if hasattr(context.get("dag_run", {}), "conf") else {}
    endpoint_id = conf.get("endpoint_id")
    update_dataset_phase(DATASET_NAME, DATAZONE_TYPE, "completed", total_rows=rows_ingested, endpoint_id=endpoint_id)


with DAG(
    dag_id=DAG_ID,
    default_args=default_args,
    description="Ingest Nike Products 66K CSV into PostgreSQL via MasterData API",
    schedule_interval=None,
    start_date=datetime(2026, 11, 13),
    catchup=False,
    tags=["nike", "postgresql", "ingest", "structured-data", "nike-products-66k"],
) as dag:
    wait_for_download = ExternalTaskSensor(
        task_id="wait_for_download",
        external_dag_id="nike_products_66k_01_download_dag",
        external_task_id="log_wf_complete",
        mode="poke",
        timeout=600,
        poke_interval=30,
    )

    t_log_start = PythonOperator(task_id="log_wf_start", python_callable=task_log_wf_start)
    t_resolve_csv = PythonOperator(task_id="resolve_csv_path", python_callable=task_resolve_csv_path)
    t_get_status = PythonOperator(task_id="get_ingest_status", python_callable=task_get_ingest_status)
    t_ingest = PythonOperator(task_id="ingest_via_api", python_callable=task_ingest_via_api)
    t_log_complete = PythonOperator(task_id="log_wf_complete", python_callable=task_log_wf_complete)

    wait_for_download >> t_log_start >> t_resolve_csv >> t_get_status >> t_ingest >> t_log_complete
