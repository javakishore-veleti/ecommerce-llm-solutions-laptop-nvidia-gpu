"""DAG #5 — Generate PgVector Embeddings for Nike Products.

Alternative vector store path to ChromaDB. Generates embeddings
and stores them in PgVector extension within PostgreSQL.
Runs in parallel with DAGs #3-#4 (ChromaDB path) after DAG #2 completes.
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

DAG_ID = "nike_products_66k_05_pgvector_embeddings_dag"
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
        purpose="generate_pgvector_embeddings_nike_products_66k",
    )
    context["ti"].xcom_push(key="wf_exec_log_id", value=log_id)
    return log_id


@non_fatal_task
def task_create_embeddings_table(**context):
    """Create the nike_products_66k.product_embeddings table with pgvector extension."""
    import psycopg2

    pg_host = Variable.get("PGVECTOR_HOST", default_var=Variable.get("POSTGRES_HOST", default_var="localhost"))
    pg_port = Variable.get("PGVECTOR_PORT", default_var=Variable.get("POSTGRES_PORT", default_var="5432"))
    pg_db = Variable.get("PGVECTOR_DB", default_var=Variable.get("POSTGRES_DB", default_var="ecommerce_llm"))
    pg_user = Variable.get("PGVECTOR_USER", default_var=Variable.get("POSTGRES_USER", default_var="postgres"))
    pg_password = Variable.get("PGVECTOR_PASSWORD", default_var=Variable.get("POSTGRES_PASSWORD", default_var="postgres"))
    pg_schema = Variable.get("PGVECTOR_SCHEMA", default_var="nike_products_66k")

    embedding_dim = int(Variable.get("EMBEDDING_DIMENSION", default_var="768"))

    conn = psycopg2.connect(host=pg_host, port=pg_port, dbname=pg_db, user=pg_user, password=pg_password)
    cur = conn.cursor()

    cur.execute(f"CREATE SCHEMA IF NOT EXISTS {pg_schema};")
    cur.execute("CREATE EXTENSION IF NOT EXISTS vector;")
    cur.execute(f"""
        CREATE TABLE IF NOT EXISTS {pg_schema}.product_embeddings (
            id SERIAL PRIMARY KEY,
            style_color VARCHAR(50),
            country_code VARCHAR(10),
            product_name TEXT,
            document_text TEXT,
            embedding vector({embedding_dim}),
            metadata JSONB,
            created_at TIMESTAMP DEFAULT NOW()
        );
        CREATE INDEX IF NOT EXISTS idx_np66k_emb_style ON {pg_schema}.product_embeddings(style_color);
        CREATE INDEX IF NOT EXISTS idx_np66k_emb_country ON {pg_schema}.product_embeddings(country_code);
    """)
    conn.commit()
    cur.close()
    conn.close()
    logger.info("%s.product_embeddings table created/verified (dim=%d)", pg_schema, embedding_dim)


@non_fatal_task
def task_fetch_products(**context):
    """Fetch distinct products from nike_products_66k.sizes for embedding."""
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
    logger.info("Fetched %d product rows for PgVector embedding", len(products))
    context["ti"].xcom_push(key="product_count", value=len(products))
    return products


@non_fatal_task
def task_generate_and_store_embeddings(**context):
    """Generate embeddings and store them in the PgVector table."""
    import json
    import psycopg2
    import requests as http_requests

    products = context["ti"].xcom_pull(task_ids="fetch_products")
    if not products:
        logger.warning("No products to embed")
        return 0

    pg_host = Variable.get("PGVECTOR_HOST", default_var=Variable.get("POSTGRES_HOST", default_var="localhost"))
    pg_port = Variable.get("PGVECTOR_PORT", default_var=Variable.get("POSTGRES_PORT", default_var="5432"))
    pg_db = Variable.get("PGVECTOR_DB", default_var=Variable.get("POSTGRES_DB", default_var="ecommerce_llm"))
    pg_user = Variable.get("PGVECTOR_USER", default_var=Variable.get("POSTGRES_USER", default_var="postgres"))
    pg_password = Variable.get("PGVECTOR_PASSWORD", default_var=Variable.get("POSTGRES_PASSWORD", default_var="postgres"))
    pg_schema = Variable.get("PGVECTOR_SCHEMA", default_var="nike_products_66k")

    embedding_server = Variable.get("EMBEDDING_SERVER", default_var="ollama")
    embedding_model = Variable.get("EMBEDDING_MODEL", default_var="nomic-embed-text")
    embedding_url = Variable.get("EMBEDDING_URL", default_var="http://localhost:11434/api/embeddings")

    conn = psycopg2.connect(host=pg_host, port=pg_port, dbname=pg_db, user=pg_user, password=pg_password)
    cur = conn.cursor()

    insert_sql = f"""
        INSERT INTO {pg_schema}.product_embeddings
            (style_color, country_code, product_name, document_text, embedding, metadata)
        VALUES (%s, %s, %s, %s, %s::vector, %s::jsonb)
    """

    batch_size = 100
    embedded_count = 0

    for i in range(0, len(products), batch_size):
        batch = products[i:i + batch_size]

        for prod in batch:
            doc_text = (
                f"{prod.get('product_name', '')} "
                f"Style: {prod.get('style_color', '')} "
                f"Country: {prod.get('country_name', '')} ({prod.get('country_code', '')}) "
                f"Price: {prod.get('price', '')} {prod.get('currency', '')} "
                f"Stock: {prod.get('stock_level', '')}"
            )

            resp = http_requests.post(
                embedding_url,
                json={"model": embedding_model, "prompt": doc_text},
                timeout=30,
            )
            resp.raise_for_status()
            embedding = resp.json().get("embedding", [])

            metadata = {
                "stock_level": str(prod.get("stock_level", "")),
                "price": str(prod.get("price", "")),
                "currency": str(prod.get("currency", "")),
            }

            cur.execute(insert_sql, (
                prod.get("style_color", ""),
                prod.get("country_code", ""),
                prod.get("product_name", ""),
                doc_text,
                str(embedding),
                json.dumps(metadata),
            ))

        conn.commit()
        embedded_count += len(batch)
        logger.info("PgVector batch %d — total=%d/%d", i // batch_size + 1, embedded_count, len(products))

    cur.close()
    conn.close()
    context["ti"].xcom_push(key="embedded_count", value=embedded_count)
    logger.info("PgVector embedding complete — %d vectors stored", embedded_count)
    return embedded_count


@non_fatal_task
def task_log_wf_complete(**context):
    """Log workflow completion to Workflows-Service."""
    log_id = context["ti"].xcom_pull(task_ids="log_wf_start", key="wf_exec_log_id")
    embedded_count = context["ti"].xcom_pull(task_ids="generate_and_store_embeddings", key="embedded_count")
    log_wf_complete(
        log_id=log_id,
        final_status="completed",
        runtime_data={"embedded_count": embedded_count},
    )


with DAG(
    dag_id=DAG_ID,
    default_args=default_args,
    description="Generate PgVector embeddings for Nike Products 66K products",
    schedule_interval=None,
    start_date=datetime(2026, 11, 13),
    catchup=False,
    tags=["nike", "pgvector", "embeddings", "postgresql", "cloud-compatible", "nike-products-66k"],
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
    t_create_table = PythonOperator(task_id="create_embeddings_table", python_callable=task_create_embeddings_table)
    t_fetch = PythonOperator(task_id="fetch_products", python_callable=task_fetch_products)
    t_embed = PythonOperator(task_id="generate_and_store_embeddings", python_callable=task_generate_and_store_embeddings)
    t_log_complete = PythonOperator(task_id="log_wf_complete", python_callable=task_log_wf_complete)

    wait_for_ingest >> t_log_start >> t_create_table >> t_fetch >> t_embed >> t_log_complete
