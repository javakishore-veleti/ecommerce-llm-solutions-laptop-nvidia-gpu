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
    // ── Product Data Model ──
    {
      name: 'product',
      schema: 'masterdata',
      description: 'Core product identity. One row per product — Nike shoes, SaaS subscriptions, or any sellable item. Supports bundled products via product_bundles.',
      columns: [
        { name: 'id', type: 'SERIAL', description: 'Primary key' },
        { name: 'product_name', type: 'VARCHAR(255)', description: 'Product display name (e.g., "Nike Air Force 1 \'07")' },
        { name: 'product_code', type: 'VARCHAR(100)', description: 'Unique product code (e.g., style_color "415445-102")' },
        { name: 'product_level', type: 'VARCHAR(20)', description: 'Single or Bundled' },
        { name: 'brand', type: 'VARCHAR(100)', description: 'Brand name (e.g., "Nike", "Adidas") — nullable' },
        { name: 'dataset_name', type: 'VARCHAR(100)', description: 'Source dataset (e.g., "nike_products_66k") — nullable' },
        { name: 'status', type: 'VARCHAR(50)', description: 'Active, Inactive, Archived' },
        { name: 'effective_start_datetime', type: 'TIMESTAMP', description: 'When the product becomes effective' },
        { name: 'effective_end_datetime', type: 'TIMESTAMP', description: 'When the product expires (nullable)' },
        { name: 'created_at', type: 'TIMESTAMP', description: 'Row creation timestamp' },
        { name: 'updated_at', type: 'TIMESTAMP', description: 'Last update timestamp' },
      ],
    },
    {
      name: 'product_variant',
      schema: 'masterdata',
      description: 'A specific sellable version of a product. For Nike: a shoe size. For SaaS: a subscription tier (e.g., "1 Month Plan"). Identity only — details are in product_variant_metadata.',
      columns: [
        { name: 'id', type: 'SERIAL', description: 'Primary key' },
        { name: 'product_id', type: 'INTEGER (FK)', description: 'References product.id' },
        { name: 'status', type: 'VARCHAR(50)', description: 'Active, Inactive' },
        { name: 'created_at', type: 'TIMESTAMP', description: 'Row creation timestamp' },
        { name: 'updated_at', type: 'TIMESTAMP', description: 'Last update timestamp' },
      ],
    },
    {
      name: 'product_variant_metadata',
      schema: 'masterdata',
      description: 'Country-specific variant details. Same SKU can appear in multiple countries with different size labels or attributes. Unique on (sku, country_code).',
      columns: [
        { name: 'id', type: 'SERIAL', description: 'Primary key' },
        { name: 'variant_id', type: 'INTEGER (FK)', description: 'References product_variant.id' },
        { name: 'sku', type: 'VARCHAR(50)', description: 'Stock Keeping Unit — unique per country' },
        { name: 'country_code', type: 'VARCHAR(10)', description: 'ISO country code (e.g., "AT", "US")' },
        { name: 'size', type: 'VARCHAR(50)', description: 'Size label (e.g., "EU 35.5", "M", "1 Month")' },
        { name: 'color', type: 'VARCHAR(100)', description: 'Color description (nullable)' },
        { name: 'additional_metadata_json', type: 'JSONB', description: 'Flexible metadata (gtin, size_us, stock_level, collected_at, etc.)' },
        { name: 'created_at', type: 'TIMESTAMP', description: 'Row creation timestamp' },
        { name: 'updated_at', type: 'TIMESTAMP', description: 'Last update timestamp' },
      ],
    },
    {
      name: 'product_rate_plan',
      schema: 'masterdata',
      description: 'Pricing for a product or variant. Supports country scoping — a single rate plan can apply to all countries or specific ones via countries_json.',
      columns: [
        { name: 'id', type: 'SERIAL', description: 'Primary key' },
        { name: 'product_id', type: 'INTEGER (FK)', description: 'References product.id' },
        { name: 'variant_id', type: 'INTEGER (FK)', description: 'References product_variant.id (nullable — product-level pricing if null)' },
        { name: 'currency', type: 'VARCHAR(10)', description: 'Currency code (EUR, USD, GBP, etc.)' },
        { name: 'price', type: 'NUMERIC(10,2)', description: 'Price amount' },
        { name: 'all_countries', type: 'BOOLEAN', description: 'True = applies to all countries, null/false = check countries_json' },
        { name: 'countries_json', type: 'JSONB', description: 'JSON array of country codes (e.g., ["AT","DE","FR"]) — null when all_countries=true' },
        { name: 'additional_metadata_json', type: 'JSONB', description: 'Extra pricing metadata (stock_level, discount_pct, etc.)' },
        { name: 'status', type: 'VARCHAR(50)', description: 'Active, Inactive, Expired' },
        { name: 'created_at', type: 'TIMESTAMP', description: 'Row creation timestamp' },
        { name: 'updated_at', type: 'TIMESTAMP', description: 'Last update timestamp' },
      ],
    },
    {
      name: 'product_subscription_type',
      schema: 'masterdata',
      description: 'Assigns a subscription type to a product variant. For Nike: "one_time" purchase. For SaaS: "monthly", "annual", etc.',
      columns: [
        { name: 'id', type: 'SERIAL', description: 'Primary key' },
        { name: 'variant_id', type: 'INTEGER (FK)', description: 'References product_variant.id' },
        { name: 'subscription_type', type: 'VARCHAR(50)', description: 'Subscription type (one_time, monthly, annual, etc.)' },
        { name: 'additional_metadata_json', type: 'JSONB', description: 'Extra subscription metadata (trial_days, renewal_policy, etc.)' },
        { name: 'status', type: 'VARCHAR(50)', description: 'Active, Inactive' },
        { name: 'created_at', type: 'TIMESTAMP', description: 'Row creation timestamp' },
        { name: 'updated_at', type: 'TIMESTAMP', description: 'Last update timestamp' },
      ],
    },
    {
      name: 'product_bundles',
      schema: 'masterdata',
      description: 'Maps bundled products to their contained products. A "Bundled" product references multiple "Single" products.',
      columns: [
        { name: 'id', type: 'SERIAL', description: 'Primary key' },
        { name: 'product_id', type: 'INTEGER (FK)', description: 'The bundled product (references product.id)' },
        { name: 'contains_product_id', type: 'INTEGER (FK)', description: 'A product contained in the bundle (references product.id)' },
        { name: 'status', type: 'VARCHAR(50)', description: 'Active, Inactive' },
        { name: 'effective_start_datetime', type: 'TIMESTAMP', description: 'When the bundle mapping becomes effective' },
        { name: 'effective_end_datetime', type: 'TIMESTAMP', description: 'When the bundle mapping expires (nullable)' },
      ],
    },
    {
      name: 'country_products',
      schema: 'masterdata',
      description: 'Maps products to countries where they are available. One row per product-country combination.',
      columns: [
        { name: 'id', type: 'SERIAL', description: 'Primary key' },
        { name: 'country_code', type: 'VARCHAR(10)', description: 'ISO country code' },
        { name: 'product_id', type: 'INTEGER (FK)', description: 'References product.id' },
        { name: 'status', type: 'VARCHAR(50)', description: 'Active, Inactive' },
        { name: 'effective_start_datetime', type: 'TIMESTAMP', description: 'When the mapping becomes effective' },
        { name: 'effective_end_datetime', type: 'TIMESTAMP', description: 'When the mapping expires (nullable)' },
      ],
    },
    // ── Dataset & Endpoint Management ──
    {
      name: 'dataset',
      schema: 'masterdata',
      description: 'Master registry of datasets with per-phase lifecycle tracking (import, persist, vector index, datalake). Each phase links to an app_end_point_def when completed.',
      columns: [
        { name: 'id', type: 'SERIAL', description: 'Primary key' },
        { name: 'name', type: 'VARCHAR', description: 'Unique dataset name (e.g., "nike_products_66k")' },
        { name: 'display_name', type: 'VARCHAR', description: 'Human-readable name' },
        { name: 'description', type: 'TEXT', description: 'Dataset description' },
        { name: 'category', type: 'VARCHAR', description: 'Dataset category (e.g., "Nike Products")' },
        { name: 'sub_category', type: 'VARCHAR', description: 'Sub-category (e.g., "Nike Products 66K")' },
        { name: 'db_schema', type: 'VARCHAR', description: 'Target DB schema for ingested data' },
        { name: 'db_table', type: 'VARCHAR', description: 'Target DB table name' },
        { name: 'total_rows', type: 'INTEGER', description: 'Number of rows ingested' },
        { name: 'pipeline_steps_json', type: 'JSONB', description: 'Ordered pipeline steps with workflow_id, type, endpoint_id' },
        { name: 'raw_data_import_status', type: 'VARCHAR', description: 'data_never_imported, in_progress, completed, failed' },
        { name: 'raw_data_import_endpoint_id', type: 'INTEGER (FK)', description: 'References app_end_point_def.id — source endpoint' },
        { name: 'raw_data_persist_status', type: 'VARCHAR', description: 'data_never_persisted, in_progress, completed, failed' },
        { name: 'raw_data_persist_endpoint_id', type: 'INTEGER (FK)', description: 'References app_end_point_def.id — persist endpoint' },
        { name: 'vector_db_index_status', type: 'VARCHAR', description: 'index_never_created, in_progress, completed, failed' },
        { name: 'vector_db_endpoint_id', type: 'INTEGER (FK)', description: 'References app_end_point_def.id — vector DB endpoint' },
        { name: 'datalake_status', type: 'VARCHAR', description: 'data_never_exported, in_progress, completed, failed' },
        { name: 'datalake_endpoint_id', type: 'INTEGER (FK)', description: 'References app_end_point_def.id — datalake endpoint' },
        { name: 'created_at', type: 'TIMESTAMP', description: 'Row creation timestamp' },
        { name: 'updated_at', type: 'TIMESTAMP', description: 'Last update timestamp' },
      ],
    },
    {
      name: 'app_end_point_def',
      schema: 'masterdata',
      description: 'Registry of all application endpoints — HuggingFace APIs, local file paths, PostgreSQL connections, ChromaDB instances, S3 buckets, etc.',
      columns: [
        { name: 'id', type: 'SERIAL', description: 'Primary key' },
        { name: 'name', type: 'VARCHAR', description: 'Display name (e.g., "HuggingFace Nike Products 66K")' },
        { name: 'description', type: 'TEXT', description: 'Endpoint description' },
        { name: 'end_point_type', type: 'VARCHAR', description: 'Type: local_file_system, partner_api, database, vector_db, etc.' },
        { name: 'source_location', type: 'VARCHAR', description: 'Source URI or path' },
        { name: 'destination_location', type: 'VARCHAR', description: 'Destination URI or path' },
        { name: 'category', type: 'VARCHAR', description: 'Category grouping' },
        { name: 'sub_category', type: 'VARCHAR', description: 'Sub-category grouping' },
        { name: 'primary_tag', type: 'VARCHAR', description: 'Primary classification tag' },
        { name: 'created_at', type: 'TIMESTAMP', description: 'Row creation timestamp' },
        { name: 'updated_at', type: 'TIMESTAMP', description: 'Last update timestamp' },
      ],
    },
    {
      name: 'settings',
      schema: 'masterdata',
      description: 'System-level operation tracking — Airflow sync, ChromaDB setup, PgVector schema creation, etc.',
      columns: [
        { name: 'id', type: 'SERIAL', description: 'Primary key' },
        { name: 'purpose', type: 'VARCHAR', description: 'Operation type (airflow_secrets_sync, chromadb_collection_create, etc.)' },
        { name: 'source', type: 'VARCHAR', description: 'Where the operation reads from' },
        { name: 'target', type: 'VARCHAR', description: 'Where the operation writes to' },
        { name: 'optional_fields', type: 'JSONB', description: 'Operation-specific key-value pairs' },
        { name: 'status', type: 'VARCHAR', description: 'pending, running, success, failed' },
        { name: 'latest_status', type: 'VARCHAR', description: 'Most recent status update' },
        { name: 'latest_status_dt', type: 'TIMESTAMP', description: 'When latest_status was set' },
        { name: 'first_status_dt', type: 'TIMESTAMP', description: 'When the first status was set' },
        { name: 'created_on', type: 'TIMESTAMP', description: 'Row creation timestamp' },
        { name: 'updated_on', type: 'TIMESTAMP', description: 'Last update timestamp' },
      ],
    },
    // ── Workflow Execution (Workflows-Service) ──
    {
      name: 'wf_exec_log',
      schema: 'public (workflows)',
      description: 'Engine-agnostic workflow execution log. Tracks every workflow run regardless of orchestrator (Airflow, Prefect, Dagster, manual).',
      columns: [
        { name: 'id', type: 'SERIAL', description: 'Primary key' },
        { name: 'wf_id', type: 'VARCHAR', description: 'Workflow identifier (e.g., Airflow dag_id)' },
        { name: 'wf_engine', type: 'VARCHAR', description: 'Workflow engine: airflow, prefect, dagster, manual' },
        { name: 'dataset_category', type: 'VARCHAR', description: 'Top-level category (e.g., "Nike Products")' },
        { name: 'dataset_sub_category', type: 'VARCHAR', description: 'Sub-category (e.g., "Nike Products 66K")' },
        { name: 'started_at', type: 'TIMESTAMP', description: 'Execution start time' },
        { name: 'final_status_dt', type: 'TIMESTAMP', description: 'When final status was set' },
        { name: 'final_status', type: 'VARCHAR', description: 'Terminal status: completed, failed, cancelled' },
        { name: 'status', type: 'VARCHAR', description: 'Current status: running, completed, failed, cancelled' },
        { name: 'purpose', type: 'VARCHAR', description: 'What the workflow does' },
        { name: 'input_data_json', type: 'JSONB', description: 'Input parameters' },
        { name: 'runtime_data_json', type: 'JSONB', description: 'Runtime output data' },
        { name: 'comments_json', type: 'JSONB', description: 'Freeform comments or error details' },
      ],
    },
    // ── Legacy / Dataset-Specific (to be migrated) ──
    {
      name: 'sizes',
      schema: 'nike_products_66k (legacy)',
      description: 'Legacy raw Nike product-size-country rows. Will be migrated to the product data model (product → product_variant → product_variant_metadata + product_rate_plan).',
      columns: [
        { name: 'id', type: 'SERIAL', description: 'Primary key' },
        { name: 'style_color', type: 'VARCHAR(50)', description: 'Nike style-colour code' },
        { name: 'country_code', type: 'VARCHAR(10)', description: 'ISO country code' },
        { name: 'gtin', type: 'VARCHAR(20)', description: 'Global Trade Item Number' },
        { name: 'product_size', type: 'VARCHAR(20)', description: 'Size label' },
        { name: 'stock_level', type: 'VARCHAR(20)', description: 'Stock level (HIGH, LOW, OOS)' },
        { name: 'price', type: 'NUMERIC(10,2)', description: 'Price in local currency' },
        { name: 'currency', type: 'VARCHAR(10)', description: 'Currency code' },
        { name: 'inserted_at', type: 'TIMESTAMP', description: 'Row insertion timestamp' },
      ],
    },
  ];

  scrollToTable(name: string): void {
    document.getElementById('table-' + name)?.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }
}
