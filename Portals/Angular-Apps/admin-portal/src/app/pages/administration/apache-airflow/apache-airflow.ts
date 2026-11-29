import { Component } from '@angular/core';
import { NgClass } from '@angular/common';
import { LucideAngularModule } from 'lucide-angular';
import {
  Workflow,
  Download,
  Database,
  Server,
  ArrowRight,
  Settings,
  Key,
  FileText,
  Play,
  Layers,
  RefreshCw,
  ChevronDown,
} from 'lucide-angular';

interface AirflowDag {
  name: string;
  dagId: string;
  description: string;
  trigger: string;
  inputs: string;
  outputs: string;
  color: string;
}

interface EnvVar {
  name: string;
  description: string;
  example: string;
  required: boolean;
}

@Component({
  selector: 'app-admin-apache-airflow',
  standalone: true,
  imports: [LucideAngularModule, NgClass],
  templateUrl: './apache-airflow.html',
  styleUrl: './apache-airflow.scss',
})
export class ApacheAirflowComponent {
  readonly Workflow = Workflow;
  readonly Download = Download;
  readonly Database = Database;
  readonly Server = Server;
  readonly ArrowRight = ArrowRight;
  readonly Settings = Settings;
  readonly Key = Key;
  readonly FileText = FileText;
  readonly Play = Play;
  readonly Layers = Layers;
  readonly RefreshCw = RefreshCw;
  readonly ChevronDown = ChevronDown;

  syncSettingsExpanded = false;

  nikeDags: AirflowDag[] = [
    {
      name: 'Download Nike Dataset',
      dagId: 'nike_sizes_download_dag',
      description: 'Downloads nike_sample_sizes_2026-11-13.csv from HuggingFace to local storage. Creates dataset and dataset_ingest rows in MasterData DB. Verifies file integrity with SHA-256 hash.',
      trigger: 'Manual or scheduled (on new dataset version)',
      inputs: 'HuggingFace dataset URL, target local path from .env',
      outputs: '~/runtime_data/datasets/NikeProducts/2026-11-13-Dataset/nike_sample_sizes_2026-11-13.csv',
      color: 'amber',
    },
    {
      name: 'Ingest into PostgreSQL',
      dagId: 'nike_sizes_postgres_ingest_dag',
      description: 'Parses the downloaded CSV, creates the nike_sizes table in MasterData PostgreSQL DB, and inserts 66,431 rows. Updates dataset_ingest status to "completed" and creates dataset_wf_exec record with purpose = "ingest_postgres".',
      trigger: 'Triggered after nike_sizes_download_dag succeeds (sensor or trigger rule)',
      inputs: 'Local CSV path from dataset_ingest table',
      outputs: 'nike_sizes table in MasterData PostgreSQL (66,431 rows)',
      color: 'blue',
    },
    {
      name: 'ChromaDB Embeddings (Local)',
      dagId: 'nike_chromadb_embeddings_dag',
      description: 'Reads product data from PostgreSQL, generates embeddings using nomic-embed-text (via Ollama), and stores vectors in a local ChromaDB collection. Used for local semantic search and RAG pipelines.',
      trigger: 'Triggered after nike_sizes_postgres_ingest_dag succeeds',
      inputs: 'nike_sizes + nike_products tables from PostgreSQL',
      outputs: 'ChromaDB collection "nike_products" with product description embeddings',
      color: 'emerald',
    },
    {
      name: 'PgVector Embeddings (PostgreSQL)',
      dagId: 'nike_pgvector_embeddings_dag',
      description: 'Generates the same embeddings but stores them in PgVector extension within the same PostgreSQL instance. Supports local, AWS RDS, Azure Database for PostgreSQL, or GCP Cloud SQL — configured via .env connection string.',
      trigger: 'Triggered after nike_sizes_postgres_ingest_dag succeeds (parallel with ChromaDB DAG)',
      inputs: 'nike_sizes + nike_products tables from PostgreSQL',
      outputs: 'nike_product_embeddings table with vector column in PostgreSQL (PgVector)',
      color: 'purple',
    },
  ];

  dagPipeline = [
    { label: 'Download DAG', color: 'amber' },
    { label: 'PostgreSQL Ingest DAG', color: 'blue' },
    { label: 'ChromaDB Embeddings DAG', color: 'emerald' },
    { label: 'PgVector Embeddings DAG', color: 'purple' },
  ];

  envVars: EnvVar[] = [
    { name: 'AIRFLOW_HOME', description: 'Airflow installation directory', example: '~/airflow', required: true },
    { name: 'AIRFLOW__CORE__DAGS_FOLDER', description: 'Path to DAGs folder in this repo', example: './Middleware/DAGS/Apache-Airflow-DAGS', required: true },
    { name: 'DATASETS_BASE_PATH', description: 'Base path for downloaded datasets', example: '~/runtime_data/datasets', required: true },
    { name: 'NIKE_DATASET_VERSION', description: 'Nike dataset version to download', example: '2026-11-13', required: true },
    { name: 'HUGGINGFACE_DATASET_URL', description: 'HuggingFace URL for Nike sizes CSV', example: 'https://huggingface.co/datasets/votiakov/nike-products-sample', required: true },
    { name: 'MASTERDATA_DB_HOST', description: 'MasterData PostgreSQL host', example: 'localhost', required: true },
    { name: 'MASTERDATA_DB_PORT', description: 'MasterData PostgreSQL port', example: '5432', required: true },
    { name: 'MASTERDATA_DB_NAME', description: 'MasterData PostgreSQL database name', example: 'masterdata', required: true },
    { name: 'MASTERDATA_DB_USER', description: 'MasterData PostgreSQL user', example: 'masterdata_user', required: true },
    { name: 'MASTERDATA_DB_PASSWORD', description: 'MasterData PostgreSQL password', example: '(from secrets)', required: true },
    { name: 'CHROMADB_HOST', description: 'ChromaDB server host (local)', example: 'localhost', required: true },
    { name: 'CHROMADB_PORT', description: 'ChromaDB server port', example: '8000', required: true },
    { name: 'PGVECTOR_ENABLED', description: 'Enable PgVector embedding storage', example: 'true', required: false },
    { name: 'PGVECTOR_DB_HOST', description: 'PgVector PostgreSQL host (can differ from MasterData for cloud)', example: 'localhost', required: false },
    { name: 'PGVECTOR_DB_PORT', description: 'PgVector PostgreSQL port', example: '5432', required: false },
    { name: 'PGVECTOR_DB_NAME', description: 'PgVector PostgreSQL database name', example: 'masterdata', required: false },
    { name: 'OLLAMA_BASE_URL', description: 'Ollama API endpoint for embedding model', example: 'http://localhost:11434', required: true },
    { name: 'EMBEDDING_MODEL', description: 'Embedding model name in Ollama', example: 'nomic-embed-text', required: true },
  ];

  toggleSyncSettings(): void {
    this.syncSettingsExpanded = !this.syncSettingsExpanded;
  }
}
