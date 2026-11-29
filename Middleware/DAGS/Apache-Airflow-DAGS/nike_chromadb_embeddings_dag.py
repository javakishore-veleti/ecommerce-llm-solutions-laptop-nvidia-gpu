"""DAG #4 — Generate ChromaDB Embeddings for Nike Products.

Reads product data from PostgreSQL, generates embeddings via the configured
inference server (Ollama, vLLM, llama.cpp — set in Airflow Variables),
and stores vectors in the ChromaDB "nike_products_66k_products" collection.
"""
import json
import logging
from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.sensors.external_task import ExternalTaskSensor
from airflow.models import Variable

from common.dag_task_utils import non_fatal_task
from common.wf_exec_log_client import log_wf_start, log_wf_complete

logger = logging.getLogger(__name__)

DAG_ID = "nike_products_66k_04_chromadb_embeddings_dag"
DATASET_CATEGORY = "Nike Products"
DATASET_SUB_CATEGORY = "Nike Products 66K"

default_args = {
    "owner": "ecommerce-llm",
    "depends_on_past": False,
    "email_on_failure": False,
    "email_on_retry": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}


@non_fatal_task
def task_log_wf_start(**context):
    """Log workflow start to Workflows-Service."""
    log_id = log_wf_start(
        wf_id=DAG_ID,
        wf_engine="airflow",
        dataset_category=DATASET_CATEGORY,
        dataset_sub_category=DATASET_SUB_CATEGORY,
        purpose="generate_chromadb_embeddings_nike_products_66k",
    )
    context["ti"].xcom_push(key="wf_exec_log_id", value=log_id)
    return log_id


@non_fatal_task
def task_fetch_products_from_postgres(**context):
    """Fetch distinct products from nike_products_66k.sizes table for embedding."""
    import psycopg2

    pg_host = Variable.get("POSTGRES_HOST", default_var="localhost")
    pg_port = Variable.get("POSTGRES_PORT", default_var="5432")
    pg_db = Variable.get("POSTGRES_DB", default_var="ecommerce_llm")
    pg_user = Variable.get("POSTGRES_USER", default_var="postgres")
    pg_password = Variable.get("POSTGRES_PASSWORD", default_var="postgres")
    pg_schema = Variable.get("POSTGRES_SCHEMA_NIKE_PRODUCTS_66K", default_var="nike_products_66k")

    conn = psycopg2.connect(host=pg_host, port=pg_port, dbname=pg_db, user=pg_user, password=pg_password)
    cur = conn.cursor()
    cur.execute(f"""
        SELECT DISTINCT style_color, product_name, country_code, country_name,
                        stock_level, price, currency
        FROM {pg_schema}.sizes
        ORDER BY style_color, country_code
    """)
    rows = cur.fetchall()
    columns = [desc[0] for desc in cur.description]
    cur.close()
    conn.close()

    products = [dict(zip(columns, row)) for row in rows]
    logger.info("Fetched %d product rows for embedding", len(products))
    context["ti"].xcom_push(key="product_count", value=len(products))
    return products


@non_fatal_task
def task_generate_embeddings(**context):
    """Generate embeddings using the configured inference server and store in ChromaDB."""
    import chromadb
    import requests as http_requests

    products = context["ti"].xcom_pull(task_ids="fetch_products_from_postgres")
    if not products:
        logger.warning("No products to embed")
        return 0

    chroma_host = Variable.get("CHROMADB_HOST", default_var="localhost")
    chroma_port = int(Variable.get("CHROMADB_PORT", default_var="8000"))
    collection_name = Variable.get("NIKE_CHROMADB_COLLECTION", default_var="nike_products_66k_products")

    embedding_server = Variable.get("EMBEDDING_SERVER", default_var="ollama")
    embedding_model = Variable.get("EMBEDDING_MODEL", default_var="nomic-embed-text")
    embedding_url = Variable.get("EMBEDDING_URL", default_var="http://localhost:11434/api/embeddings")

    client = chromadb.HttpClient(host=chroma_host, port=chroma_port)
    collection = client.get_or_create_collection(name=collection_name)

    batch_size = 100
    embedded_count = 0

    for i in range(0, len(products), batch_size):
        batch = products[i:i + batch_size]
        documents = []
        ids = []
        metadatas = []

        for idx, prod in enumerate(batch):
            doc_text = (
                f"{prod.get('product_name', '')} "
                f"Style: {prod.get('style_color', '')} "
                f"Country: {prod.get('country_name', '')} ({prod.get('country_code', '')}) "
                f"Price: {prod.get('price', '')} {prod.get('currency', '')} "
                f"Stock: {prod.get('stock_level', '')}"
            )
            documents.append(doc_text)
            ids.append(f"{prod.get('style_color', '')}_{prod.get('country_code', '')}_{i + idx}")
            metadatas.append({
                "style_color": str(prod.get("style_color", "")),
                "country_code": str(prod.get("country_code", "")),
                "stock_level": str(prod.get("stock_level", "")),
                "price": str(prod.get("price", "")),
                "currency": str(prod.get("currency", "")),
            })

        embeddings = []
        for doc in documents:
            resp = http_requests.post(
                embedding_url,
                json={"model": embedding_model, "prompt": doc},
                timeout=30,
            )
            resp.raise_for_status()
            embeddings.append(resp.json().get("embedding", []))

        collection.upsert(
            ids=ids,
            documents=documents,
            embeddings=embeddings,
            metadatas=metadatas,
        )
        embedded_count += len(batch)
        logger.info("Embedded batch %d — total=%d/%d", i // batch_size + 1, embedded_count, len(products))

    context["ti"].xcom_push(key="embedded_count", value=embedded_count)
    logger.info("ChromaDB embedding complete — %d vectors stored", embedded_count)
    return embedded_count


@non_fatal_task
def task_log_wf_complete(**context):
    """Log workflow completion to Workflows-Service."""
    log_id = context["ti"].xcom_pull(task_ids="log_wf_start", key="wf_exec_log_id")
    embedded_count = context["ti"].xcom_pull(task_ids="generate_embeddings", key="embedded_count")
    log_wf_complete(
        log_id=log_id,
        final_status="completed",
        runtime_data={"embedded_count": embedded_count},
    )


with DAG(
    dag_id=DAG_ID,
    default_args=default_args,
    description="Generate ChromaDB embeddings for Nike Products 66K products",
    schedule_interval=None,
    start_date=datetime(2026, 11, 13),
    catchup=False,
    tags=["nike", "chromadb", "embeddings", "ollama", "vllm", "rag", "nike-products-66k"],
) as dag:
    wait_for_collection = ExternalTaskSensor(
        task_id="wait_for_chromadb_collection",
        external_dag_id="nike_products_66k_03_chromadb_collection_dag",
        external_task_id="log_wf_complete",
        mode="poke",
        timeout=600,
        poke_interval=30,
    )

    t_log_start = PythonOperator(task_id="log_wf_start", python_callable=task_log_wf_start)
    t_fetch = PythonOperator(task_id="fetch_products_from_postgres", python_callable=task_fetch_products_from_postgres)
    t_embed = PythonOperator(task_id="generate_embeddings", python_callable=task_generate_embeddings)
    t_log_complete = PythonOperator(task_id="log_wf_complete", python_callable=task_log_wf_complete)

    wait_for_collection >> t_log_start >> t_fetch >> t_embed >> t_log_complete
