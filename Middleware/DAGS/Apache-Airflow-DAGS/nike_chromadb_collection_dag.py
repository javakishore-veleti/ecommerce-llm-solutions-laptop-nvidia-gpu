"""DAG #3 — Create ChromaDB Collection for Nike Products.

Creates (or verifies) the ChromaDB collection "nike_products" with
the required metadata schema. Does not generate embeddings.
Runs in parallel with DAG #5 (PgVector) after DAG #2 completes.
"""
import logging
from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.sensors.external_task import ExternalTaskSensor
from airflow.models import Variable

from common.dag_task_utils import non_fatal_task
from common.wf_exec_log_client import log_wf_start, log_wf_complete

logger = logging.getLogger(__name__)

DAG_ID = "nike_products_66k_03_chromadb_collection_dag"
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
    """Log workflow start to Workflows-Service."""
    log_id = log_wf_start(
        wf_id=DAG_ID,
        wf_engine="airflow",
        dataset_category=DATASET_CATEGORY,
        dataset_sub_category=DATASET_SUB_CATEGORY,
        purpose="create_chromadb_collection_nike_products_66k",
    )
    context["ti"].xcom_push(key="wf_exec_log_id", value=log_id)
    return log_id


@non_fatal_task
def task_create_collection(**context):
    """Create or verify the ChromaDB collection 'nike_products'."""
    import chromadb

    chroma_host = Variable.get("CHROMADB_HOST", default_var="localhost")
    chroma_port = int(Variable.get("CHROMADB_PORT", default_var="8000"))
    collection_name = Variable.get("NIKE_CHROMADB_COLLECTION", default_var="nike_products_66k_products")

    client = chromadb.HttpClient(host=chroma_host, port=chroma_port)

    collection = client.get_or_create_collection(
        name=collection_name,
        metadata={
            "description": "Nike products embeddings for semantic search and RAG",
            "dataset": "nike_sample_sizes_2026-11-13",
            "fields": "style_color,product_name,country,price,currency,stock_level",
        },
    )

    logger.info(
        "ChromaDB collection '%s' ready — count=%d",
        collection_name, collection.count(),
    )
    context["ti"].xcom_push(key="collection_name", value=collection_name)
    context["ti"].xcom_push(key="collection_count", value=collection.count())
    return collection_name


@non_fatal_task
def task_log_wf_complete(**context):
    """Log workflow completion to Workflows-Service."""
    log_id = context["ti"].xcom_pull(task_ids="log_wf_start", key="wf_exec_log_id")
    collection_name = context["ti"].xcom_pull(task_ids="create_collection", key="collection_name")
    log_wf_complete(
        log_id=log_id,
        final_status="completed",
        runtime_data={"collection_name": collection_name},
    )


with DAG(
    dag_id=DAG_ID,
    default_args=default_args,
    description="Create ChromaDB collection for Nike Products 66K products",
    schedule_interval=None,
    start_date=datetime(2026, 11, 13),
    catchup=False,
    tags=["nike", "chromadb", "schema", "vector-store", "nike-products-66k"],
) as dag:
    wait_for_ingest = ExternalTaskSensor(
        task_id="wait_for_postgres_ingest",
        external_dag_id="nike_products_66k_02_postgres_ingest_dag",
        external_task_id="log_wf_complete",
        mode="poke",
        timeout=600,
        poke_interval=30,
    )

    t_log_start = PythonOperator(task_id="log_wf_start", python_callable=task_log_wf_start)
    t_create = PythonOperator(task_id="create_collection", python_callable=task_create_collection)
    t_log_complete = PythonOperator(task_id="log_wf_complete", python_callable=task_log_wf_complete)

    wait_for_ingest >> t_log_start >> t_create >> t_log_complete
