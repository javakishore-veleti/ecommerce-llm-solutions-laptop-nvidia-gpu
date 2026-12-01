"""DAG #1 — Download Nike Products 66K Dataset from HuggingFace.

Downloads nike_sample_sizes_2026-11-13.csv to local storage.
Verifies file integrity with SHA-256 hash.
"""
import hashlib
import logging
import os
from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.models import Variable

from common.dag_task_utils import non_fatal_task
from common.wf_exec_log_client import log_wf_start, log_wf_complete
from common.dataset_phase_client import update_dataset_phase

logger = logging.getLogger(__name__)

DAG_ID = "nike_products_66k_01_download_dag"
DATASET_NAME = "nike_products_66k"
DATAZONE_TYPE = "raw_data_import"
DATASET_CATEGORY = "Nike Products"
DATASET_SUB_CATEGORY = "Nike Products 66K"

default_args = {
    "owner": "ecommerce-llm",
    "depends_on_past": False,
    "email_on_failure": False,
    "email_on_retry": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=2),
}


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
        purpose="download_nike_products_66k_csv",
        input_data={
            "source": "huggingface",
            "dataset": "nike_sample_sizes_2026-11-13.csv",
        },
    )
    context["ti"].xcom_push(key="wf_exec_log_id", value=log_id)
    return log_id


@non_fatal_task
def task_download_dataset(**context):
    """Download dataset CSV from HuggingFace to local storage."""
    dataset_url = Variable.get("NIKE_DATASET_URL", default_var="")
    target_dir = Variable.get("NIKE_DATASET_LOCAL_DIR_NIKE_PRODUCTS_66K_AIRFLOW_DOCKER_CONTAINER", default_var=
        "/opt/airflow/data/datasets/NikeProducts/nike_products_66k"
    )
    target_file = os.path.join(target_dir, "nike_sample_sizes_2026-11-13.csv")

    os.makedirs(target_dir, exist_ok=True)

    if os.path.exists(target_file):
        logger.info("Dataset already exists at %s — skipping download", target_file)
        context["ti"].xcom_push(key="csv_path", value=target_file)
        return target_file

    logger.info("Downloading Nike dataset from %s to %s", dataset_url, target_file)

    hf_token = Variable.get("HUGGINGFACE_TOKEN", default_var="")
    headers = {"Authorization": f"Bearer {hf_token}"} if hf_token else {}

    import requests
    resp = requests.get(dataset_url, headers=headers, stream=True, timeout=300)
    resp.raise_for_status()

    with open(target_file, "wb") as f:
        for chunk in resp.iter_content(chunk_size=8192):
            f.write(chunk)

    logger.info("Download complete — %s", target_file)
    context["ti"].xcom_push(key="csv_path", value=target_file)
    return target_file


@non_fatal_task
def task_verify_integrity(**context):
    """Verify SHA-256 hash of the downloaded file."""
    csv_path = context["ti"].xcom_pull(task_ids="download_dataset", key="csv_path")
    if not csv_path or not os.path.exists(csv_path):
        logger.warning("CSV path not found — skipping integrity check")
        return None

    expected_hash = Variable.get("NIKE_DATASET_SHA256", default_var="")
    if not expected_hash:
        logger.info("No expected SHA-256 configured — skipping hash verification")
        return "skipped"

    sha256 = hashlib.sha256()
    with open(csv_path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            sha256.update(chunk)
    actual_hash = sha256.hexdigest()

    if actual_hash != expected_hash:
        raise ValueError(f"SHA-256 mismatch: expected={expected_hash} actual={actual_hash}")

    logger.info("SHA-256 verified — %s", actual_hash)
    return actual_hash


@non_fatal_task
def task_log_wf_complete(**context):
    """Log workflow completion to Workflows-Service and update dataset phase to completed."""
    log_id = context["ti"].xcom_pull(task_ids="log_wf_start", key="wf_exec_log_id")
    csv_path = context["ti"].xcom_pull(task_ids="download_dataset", key="csv_path")
    log_wf_complete(
        log_id=log_id,
        final_status="completed",
        runtime_data={"csv_path": csv_path},
    )
    conf = context.get("dag_run", {}).conf or {} if hasattr(context.get("dag_run", {}), "conf") else {}
    endpoint_id = conf.get("endpoint_id")
    update_dataset_phase(DATASET_NAME, DATAZONE_TYPE, "completed", endpoint_id=endpoint_id)


with DAG(
    dag_id=DAG_ID,
    default_args=default_args,
    description="Download Nike Products 66K dataset from HuggingFace",
    schedule_interval=None,
    start_date=datetime(2026, 11, 13),
    catchup=False,
    tags=["nike", "download", "huggingface", "dataset-ingestion", "nike-products-66k"],
) as dag:
    t_log_start = PythonOperator(task_id="log_wf_start", python_callable=task_log_wf_start)
    t_download = PythonOperator(task_id="download_dataset", python_callable=task_download_dataset)
    t_verify = PythonOperator(task_id="verify_integrity", python_callable=task_verify_integrity)
    t_log_complete = PythonOperator(task_id="log_wf_complete", python_callable=task_log_wf_complete)

    t_log_start >> t_download >> t_verify >> t_log_complete
