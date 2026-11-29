import { Component } from '@angular/core';
import { LucideAngularModule } from 'lucide-angular';
import {
  Database,
  Table,
  ArrowRight,
  FileText,
  HardDrive,
  Workflow,
} from 'lucide-angular';

interface DbColumn {
  name: string;
  type: string;
  description: string;
}

interface DbTable {
  name: string;
  schema: string;
  description: string;
  columns: DbColumn[];
}

@Component({
  selector: 'app-dm-db-tables',
  standalone: true,
  imports: [LucideAngularModule],
  templateUrl: './db-tables.html',
  styleUrl: './db-tables.scss',
})
export class DbTablesComponent {
  readonly Database = Database;
  readonly Table = Table;
  readonly ArrowRight = ArrowRight;
  readonly FileText = FileText;
  readonly HardDrive = HardDrive;
  readonly Workflow = Workflow;

  tables: DbTable[] = [
    {
      name: 'dataset',
      schema: 'master_data',
      description: 'Master registry of all datasets — Nike products, AWS reviews, or any future dataset. One row per dataset version.',
      columns: [
        { name: 'id', type: 'UUID', description: 'Primary key' },
        { name: 'name', type: 'VARCHAR', description: 'Dataset name (e.g., "Nike Products Sizes Sample")' },
        { name: 'source', type: 'VARCHAR', description: 'Source provider (HuggingFace, CartPie, AWS, Kaggle)' },
        { name: 'source_url', type: 'VARCHAR', description: 'Original download URL' },
        { name: 'version', type: 'VARCHAR', description: 'Dataset version (e.g., "2026-11-13")' },
        { name: 'file_name', type: 'VARCHAR', description: 'Original file name (e.g., "nike_sample_sizes_2026-11-13.csv")' },
        { name: 'file_format', type: 'VARCHAR', description: 'CSV, Parquet, JSON, etc.' },
        { name: 'row_count', type: 'INTEGER', description: 'Number of rows in the dataset (e.g., 66431)' },
        { name: 'category', type: 'VARCHAR', description: 'Dataset category (product-catalog, reviews, pricing)' },
        { name: 'description', type: 'TEXT', description: 'Human-readable dataset description' },
        { name: 'status', type: 'VARCHAR', description: 'active, archived, superseded' },
        { name: 'created_at', type: 'TIMESTAMP', description: 'Row creation timestamp' },
        { name: 'updated_at', type: 'TIMESTAMP', description: 'Last update timestamp' },
      ],
    },
    {
      name: 'dataset_ingest',
      schema: 'master_data',
      description: 'Tracks where each dataset is stored — local disk, AWS S3, Azure Blob, GCP Cloud Storage, file server, or any other location. Multiple rows per dataset if stored in multiple locations.',
      columns: [
        { name: 'id', type: 'UUID', description: 'Primary key' },
        { name: 'dataset_id', type: 'UUID (FK)', description: 'References dataset.id' },
        { name: 'storage_type', type: 'VARCHAR', description: 'local, aws_s3, azure_blob, gcp_storage, file_server, other' },
        { name: 'storage_path', type: 'VARCHAR', description: 'Full path or URI (e.g., ~/runtime_data/datasets/NikeProducts/2026-11-13-Dataset/)' },
        { name: 'bucket_name', type: 'VARCHAR', description: 'S3 bucket / Azure container / GCS bucket (nullable for local)' },
        { name: 'file_hash', type: 'VARCHAR', description: 'SHA-256 hash of the downloaded file for integrity verification' },
        { name: 'file_size_bytes', type: 'BIGINT', description: 'File size in bytes' },
        { name: 'ingested_at', type: 'TIMESTAMP', description: 'When the ingestion completed' },
        { name: 'status', type: 'VARCHAR', description: 'pending, downloading, completed, failed, deleted' },
        { name: 'error_message', type: 'TEXT', description: 'Error details if status = failed' },
        { name: 'created_at', type: 'TIMESTAMP', description: 'Row creation timestamp' },
      ],
    },
    {
      name: 'dataset_wf_exec',
      schema: 'master_data',
      description: 'Links workflow executions to datasets — tracks which Airflow DAG run processed which dataset, and for what purpose (download, transform, llm_inference, llm_fine_tuning, embedding_generation).',
      columns: [
        { name: 'id', type: 'UUID', description: 'Primary key' },
        { name: 'dataset_id', type: 'UUID (FK)', description: 'References dataset.id' },
        { name: 'dataset_ingest_id', type: 'UUID (FK)', description: 'References dataset_ingest.id (nullable)' },
        { name: 'workflow_name', type: 'VARCHAR', description: 'Airflow DAG name (e.g., "nike_sizes_download_dag")' },
        { name: 'workflow_run_id', type: 'VARCHAR', description: 'Airflow DAG run ID' },
        { name: 'purpose', type: 'VARCHAR', description: 'download, transform, llm_inference, llm_fine_tuning, embedding_generation, validation' },
        { name: 'started_at', type: 'TIMESTAMP', description: 'Workflow execution start time' },
        { name: 'completed_at', type: 'TIMESTAMP', description: 'Workflow execution end time (nullable if running)' },
        { name: 'status', type: 'VARCHAR', description: 'queued, running, success, failed, cancelled' },
        { name: 'output_summary', type: 'TEXT', description: 'Summary of what the workflow produced (e.g., "Downloaded 66431 rows, loaded into nike_sizes table")' },
        { name: 'error_message', type: 'TEXT', description: 'Error details if status = failed' },
        { name: 'created_at', type: 'TIMESTAMP', description: 'Row creation timestamp' },
      ],
    },
    {
      name: 'settings',
      schema: 'master_data',
      description: 'Tracks system-level operations — Airflow secrets sync, ChromaDB collection creation, PgVector schema setup, dataset downloads, and embedding generation runs. Each row is one operation with its status lifecycle.',
      columns: [
        { name: 'id', type: 'UUID', description: 'Primary key' },
        { name: 'purpose', type: 'VARCHAR', description: 'Operation type (airflow_secrets_sync, chromadb_collection_create, pgvector_schema_create, dataset_download, embedding_generation)' },
        { name: 'source', type: 'VARCHAR', description: 'Where the operation reads from (.env, PostgreSQL table, HuggingFace, etc.)' },
        { name: 'target', type: 'VARCHAR', description: 'Where the operation writes to (Airflow Secrets, ChromaDB collection, PgVector table, local disk)' },
        { name: 'optional_fields', type: 'JSONB', description: 'Flexible key-value pairs for operation-specific details (e.g., collection_name, variables_synced, error_detail)' },
        { name: 'status', type: 'VARCHAR', description: 'Current status: pending, running, success, failed' },
        { name: 'latest_status', type: 'VARCHAR', description: 'Most recent status update (may differ from status during retries)' },
        { name: 'latest_status_dt', type: 'TIMESTAMP', description: 'When the latest_status was last set' },
        { name: 'first_status_dt', type: 'TIMESTAMP', description: 'When the first status was set (operation start time)' },
        { name: 'created_on', type: 'TIMESTAMP', description: 'Row creation timestamp' },
        { name: 'updated_on', type: 'TIMESTAMP', description: 'Last update timestamp' },
        { name: 'created_by', type: 'VARCHAR', description: 'Who created this record (system, airflow, user email)' },
        { name: 'updated_by', type: 'VARCHAR', description: 'Who last updated this record' },
      ],
    },
    {
      name: 'wf_exec_log',
      schema: 'workflows (public)',
      description: 'Engine-agnostic workflow execution log. Tracks every workflow run regardless of orchestrator (Airflow, Prefect, Dagster, manual). Supports dataset_category and dataset_sub_category for filtering (e.g., "Nike Products" / "Nike Products 66K").',
      columns: [
        { name: 'id', type: 'SERIAL', description: 'Surrogate primary key (auto-increment)' },
        { name: 'wf_id', type: 'VARCHAR', description: 'Workflow identifier (e.g., Airflow dag_id like "nike_products_66k_download_dag")' },
        { name: 'wf_engine', type: 'VARCHAR', description: 'Workflow engine: airflow, prefect, dagster, manual, etc.' },
        { name: 'dataset_category', type: 'VARCHAR', description: 'Top-level dataset category (e.g., "Nike Products", "AWS Reviews")' },
        { name: 'dataset_sub_category', type: 'VARCHAR', description: 'Sub-category within the dataset (e.g., "Nike Products 66K", "Nike Customers Data")' },
        { name: 'started_at', type: 'TIMESTAMP', description: 'Workflow execution start time' },
        { name: 'final_status_dt', type: 'TIMESTAMP', description: 'When the final status was set (completion or failure time)' },
        { name: 'final_status', type: 'VARCHAR', description: 'Terminal status: completed, failed, cancelled' },
        { name: 'status', type: 'VARCHAR', description: 'Current status: running, completed, failed, cancelled' },
        { name: 'purpose', type: 'VARCHAR', description: 'What the workflow does (download_nike_products_66k_csv, ingest_postgres, generate_embeddings, etc.)' },
        { name: 'input_data_json', type: 'JSONB', description: 'Input parameters passed to the workflow (source URL, config, etc.)' },
        { name: 'runtime_data_json', type: 'JSONB', description: 'Runtime output data (rows_ingested, embedded_count, csv_path, etc.)' },
        { name: 'comments_json', type: 'JSONB', description: 'Freeform comments or error details as JSON' },
      ],
    },
    {
      name: 'sizes',
      schema: 'nike_products_66k',
      description: 'Raw Nike product-size-country rows from the 66K CSV (nike_sample_sizes_2026-11-13.csv). One row per product size per country. Ingested by DAG #2.',
      columns: [
        { name: 'id', type: 'SERIAL', description: 'Primary key' },
        { name: 'style_color', type: 'VARCHAR(50)', description: 'Nike style-colour code (e.g., IB1873-001)' },
        { name: 'product_name', type: 'TEXT', description: 'Product display name' },
        { name: 'country_code', type: 'VARCHAR(10)', description: 'ISO country code' },
        { name: 'country_name', type: 'VARCHAR(100)', description: 'Country display name' },
        { name: 'gtin', type: 'VARCHAR(20)', description: 'Global Trade Item Number (barcode)' },
        { name: 'nike_size', type: 'VARCHAR(20)', description: 'Nike size label (e.g., 10, 10.5, M, L)' },
        { name: 'stock_level', type: 'VARCHAR(20)', description: 'Stock level indicator (IN_STOCK, LOW, OOS)' },
        { name: 'price', type: 'NUMERIC(10,2)', description: 'Product price in local currency' },
        { name: 'currency', type: 'VARCHAR(10)', description: 'Currency code (USD, EUR, GBP, etc.)' },
        { name: 'url', type: 'TEXT', description: 'Nike.com product URL' },
        { name: 'scraped_at', type: 'TIMESTAMP', description: 'When the data was scraped from Nike.com' },
        { name: 'inserted_at', type: 'TIMESTAMP', description: 'Row insertion timestamp' },
      ],
    },
    {
      name: 'products',
      schema: 'nike_products_66k',
      description: 'Deduplicated Nike products derived from sizes table. One row per unique style_color. Aggregates country count and price range.',
      columns: [
        { name: 'id', type: 'SERIAL', description: 'Primary key' },
        { name: 'style_color', type: 'VARCHAR(50)', description: 'Nike style-colour code (unique)' },
        { name: 'product_name', type: 'TEXT', description: 'Product display name' },
        { name: 'category', type: 'VARCHAR(100)', description: 'Product category (Shoes, Apparel, etc.)' },
        { name: 'sub_category', type: 'VARCHAR(100)', description: 'Product sub-category (Running, Basketball, etc.)' },
        { name: 'description', type: 'TEXT', description: 'Product description (LLM-generated or scraped)' },
        { name: 'countries_available', type: 'INTEGER', description: 'Number of countries where product is available' },
        { name: 'min_price', type: 'NUMERIC(10,2)', description: 'Lowest price across all countries' },
        { name: 'max_price', type: 'NUMERIC(10,2)', description: 'Highest price across all countries' },
        { name: 'created_at', type: 'TIMESTAMP', description: 'Row creation timestamp' },
        { name: 'updated_at', type: 'TIMESTAMP', description: 'Last update timestamp' },
      ],
    },
    {
      name: 'product_embeddings',
      schema: 'nike_products_66k',
      description: 'PgVector embeddings for Nike products. Generated by DAG #5 using the configured embedding model (e.g., nomic-embed-text via Ollama). Alternative to ChromaDB vector store.',
      columns: [
        { name: 'id', type: 'SERIAL', description: 'Primary key' },
        { name: 'style_color', type: 'VARCHAR(50)', description: 'Nike style-colour code' },
        { name: 'country_code', type: 'VARCHAR(10)', description: 'ISO country code' },
        { name: 'product_name', type: 'TEXT', description: 'Product display name' },
        { name: 'document_text', type: 'TEXT', description: 'Concatenated text used to generate the embedding' },
        { name: 'embedding', type: 'vector(768)', description: 'PgVector embedding (768-dim by default, configurable via EMBEDDING_DIMENSION)' },
        { name: 'metadata', type: 'JSONB', description: 'Additional metadata (stock_level, price, currency)' },
        { name: 'created_at', type: 'TIMESTAMP', description: 'Row creation timestamp' },
      ],
    },
  ];

  scrollToTable(name: string): void {
    document.getElementById('table-' + name)?.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }
}
