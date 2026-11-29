"""DAG #2 — Ingest Nike Products 66K CSV into PostgreSQL.

Parses the downloaded CSV, creates the nike_products_66k.sizes table
in PostgreSQL, and inserts 66,431 rows.
"""
import csv
import logging
import os
from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.sensors.external_task import ExternalTaskSensor
from airflow.models import Variable

from common.dag_task_utils import non_fatal_task
from common.wf_exec_log_client import log_wf_start, log_wf_complete

logger = logging.getLogger(__name__)

DAG_ID = "nike_products_66k_02_postgres_ingest_dag"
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
        purpose="ingest_nike_products_66k_postgres",
    )
    context["ti"].xcom_push(key="wf_exec_log_id", value=log_id)
    return log_id


@non_fatal_task
def task_resolve_csv_path(**context):
    """Resolve the CSV path from Airflow Variables or DAG #1 output."""
    csv_path = Variable.get("NIKE_DATASET_CSV_PATH_NIKE_PRODUCTS_66K", default_var=os.path.expanduser(
        "~/runtime_data/datasets/NikeProducts/2026-11-13-Dataset/nike_sample_sizes_2026-11-13.csv"
    ))
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"Nike CSV not found at {csv_path}")
    logger.info("CSV path resolved: %s", csv_path)
    context["ti"].xcom_push(key="csv_path", value=csv_path)
    return csv_path


@non_fatal_task
def task_create_schema_and_table(**context):
    """Create the nike_products_66k schema and sizes table in PostgreSQL."""
    import psycopg2

    pg_host = Variable.get("POSTGRES_HOST", default_var="localhost")
    pg_port = Variable.get("POSTGRES_PORT", default_var="5432")
    pg_db = Variable.get("POSTGRES_DB", default_var="ecommerce_llm")
    pg_user = Variable.get("POSTGRES_USER", default_var="postgres")
    pg_password = Variable.get("POSTGRES_PASSWORD", default_var="postgres")
    pg_schema = Variable.get("POSTGRES_SCHEMA_NIKE_PRODUCTS_66K", default_var="nike_products_66k")

    conn = psycopg2.connect(host=pg_host, port=pg_port, dbname=pg_db, user=pg_user, password=pg_password)
    cur = conn.cursor()
    cur.execute(f"CREATE SCHEMA IF NOT EXISTS {pg_schema};")
    cur.execute(f"""
        CREATE TABLE IF NOT EXISTS {pg_schema}.sizes (
            id SERIAL PRIMARY KEY,
            style_color VARCHAR(50),
            product_name TEXT,
            country_code VARCHAR(10),
            country_name VARCHAR(100),
            gtin VARCHAR(20),
            nike_size VARCHAR(20),
            stock_level VARCHAR(20),
            price NUMERIC(10, 2),
            currency VARCHAR(10),
            url TEXT,
            scraped_at TIMESTAMP,
            inserted_at TIMESTAMP DEFAULT NOW()
        );
        CREATE INDEX IF NOT EXISTS idx_np66k_sizes_style_color ON {pg_schema}.sizes(style_color);
        CREATE INDEX IF NOT EXISTS idx_np66k_sizes_country_code ON {pg_schema}.sizes(country_code);
        CREATE INDEX IF NOT EXISTS idx_np66k_sizes_gtin ON {pg_schema}.sizes(gtin);
    """)
    conn.commit()
    cur.close()
    conn.close()
    logger.info("%s.sizes table created/verified", pg_schema)


@non_fatal_task
def task_ingest_csv(**context):
    """Parse CSV and insert rows into the nike_products_66k.sizes table."""
    import psycopg2

    csv_path = context["ti"].xcom_pull(task_ids="resolve_csv_path", key="csv_path")
    if not csv_path:
        raise ValueError("CSV path not available from resolve_csv_path task")

    pg_host = Variable.get("POSTGRES_HOST", default_var="localhost")
    pg_port = Variable.get("POSTGRES_PORT", default_var="5432")
    pg_db = Variable.get("POSTGRES_DB", default_var="ecommerce_llm")
    pg_user = Variable.get("POSTGRES_USER", default_var="postgres")
    pg_password = Variable.get("POSTGRES_PASSWORD", default_var="postgres")
    pg_schema = Variable.get("POSTGRES_SCHEMA_NIKE_PRODUCTS_66K", default_var="nike_products_66k")

    conn = psycopg2.connect(host=pg_host, port=pg_port, dbname=pg_db, user=pg_user, password=pg_password)
    cur = conn.cursor()

    row_count = 0
    batch_size = 1000
    batch = []

    insert_sql = f"""
        INSERT INTO {pg_schema}.sizes (style_color, product_name, country_code, country_name,
                                gtin, nike_size, stock_level, price, currency, url, scraped_at)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    with open(csv_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            batch.append((
                row.get("style_color", ""),
                row.get("product_name", ""),
                row.get("country_code", ""),
                row.get("country_name", ""),
                row.get("gtin", ""),
                row.get("nike_size", ""),
                row.get("stock_level", ""),
                row.get("price") or None,
                row.get("currency", ""),
                row.get("url", ""),
                row.get("scraped_at") or None,
            ))
            if len(batch) >= batch_size:
                cur.executemany(insert_sql, batch)
                conn.commit()
                row_count += len(batch)
                batch = []

        if batch:
            cur.executemany(insert_sql, batch)
            conn.commit()
            row_count += len(batch)

    cur.close()
    conn.close()
    logger.info("Ingested %d rows into %s.sizes", row_count, pg_schema)
    context["ti"].xcom_push(key="row_count", value=row_count)
    return row_count


@non_fatal_task
def task_log_wf_complete(**context):
    """Log workflow completion to Workflows-Service."""
    log_id = context["ti"].xcom_pull(task_ids="log_wf_start", key="wf_exec_log_id")
    row_count = context["ti"].xcom_pull(task_ids="ingest_csv", key="row_count")
    log_wf_complete(
        log_id=log_id,
        final_status="completed",
        runtime_data={"rows_ingested": row_count},
    )


with DAG(
    dag_id=DAG_ID,
    default_args=default_args,
    description="Ingest Nike Products 66K CSV into PostgreSQL",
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
    t_create_table = PythonOperator(task_id="create_schema_and_table", python_callable=task_create_schema_and_table)
    t_ingest = PythonOperator(task_id="ingest_csv", python_callable=task_ingest_csv)
    t_log_complete = PythonOperator(task_id="log_wf_complete", python_callable=task_log_wf_complete)

    wait_for_download >> t_log_start >> t_resolve_csv >> t_create_table >> t_ingest >> t_log_complete

