import { Component } from '@angular/core';
import { LucideAngularModule } from 'lucide-angular';
import {
  Workflow,
  ArrowRight,
  Settings,
  FileText,
  RefreshCw,
  ChevronDown,
  Server,
  Upload,
  CheckCircle,
  AlertTriangle,
} from 'lucide-angular';

interface EnvVar {
  name: string;
  description: string;
  example: string;
  required: boolean;
}

@Component({
  selector: 'app-admin-apache-airflow',
  standalone: true,
  imports: [LucideAngularModule],
  templateUrl: './apache-airflow.html',
  styleUrl: './apache-airflow.scss',
})
export class ApacheAirflowComponent {
  readonly Workflow = Workflow;
  readonly ArrowRight = ArrowRight;
  readonly Settings = Settings;
  readonly FileText = FileText;
  readonly RefreshCw = RefreshCw;
  readonly ChevronDown = ChevronDown;
  readonly Server = Server;
  readonly Upload = Upload;
  readonly CheckCircle = CheckCircle;
  readonly AlertTriangle = AlertTriangle;

  syncSettingsExpanded = false;
  syncStatus: 'idle' | 'syncing' | 'success' | 'error' = 'idle';
  lastSyncTime: string | null = null;

  envVars: EnvVar[] = [
    // Dataset source
    { name: 'NIKE_DATASET_URL', description: 'HuggingFace CSV download URL', example: 'https://huggingface.co/datasets/votiakov/nike-products-sample/resolve/main/nike_sample_sizes_2026-11-13.csv', required: true },
    { name: 'NIKE_DATASET_LOCAL_DIR', description: 'Local directory for downloaded dataset', example: '~/runtime_data/datasets/NikeProducts/2026-11-13-Dataset', required: true },
    { name: 'NIKE_DATASET_CSV_PATH', description: 'Full path to the downloaded CSV file', example: '~/runtime_data/datasets/NikeProducts/2026-11-13-Dataset/nike_sample_sizes_2026-11-13.csv', required: true },
    // PostgreSQL (shared DB, dataset-specific schemas)
    { name: 'POSTGRES_HOST', description: 'PostgreSQL host for MasterData DB', example: 'localhost', required: true },
    { name: 'POSTGRES_PORT', description: 'PostgreSQL port', example: '5432', required: true },
    { name: 'POSTGRES_DB', description: 'PostgreSQL database name', example: 'ecommerce_llm', required: true },
    { name: 'POSTGRES_USER', description: 'PostgreSQL user', example: 'postgres', required: true },
    { name: 'POSTGRES_PASSWORD', description: 'PostgreSQL password (synced as Airflow Secret)', example: '(from secrets)', required: true },
    { name: 'POSTGRES_SCHEMA_NIKE_PRODUCTS_66K', description: 'PostgreSQL schema for Nike Products 66K dataset tables (sizes, products)', example: 'nike_products_66k', required: true },
    // ChromaDB
    { name: 'CHROMADB_HOST', description: 'ChromaDB server host', example: 'localhost', required: true },
    { name: 'CHROMADB_PORT', description: 'ChromaDB server port', example: '8000', required: true },
    { name: 'NIKE_CHROMADB_COLLECTION', description: 'ChromaDB collection name for Nike 66K embeddings', example: 'nike_products_66k_products', required: true },
    // PgVector (can be same or different PostgreSQL instance)
    { name: 'PGVECTOR_ENABLED', description: 'Enable PgVector embedding storage', example: 'true', required: false },
    { name: 'PGVECTOR_HOST', description: 'PgVector PostgreSQL host (defaults to POSTGRES_HOST)', example: 'localhost', required: false },
    { name: 'PGVECTOR_PORT', description: 'PgVector PostgreSQL port', example: '5432', required: false },
    { name: 'PGVECTOR_DB', description: 'PgVector PostgreSQL database', example: 'ecommerce_llm', required: false },
    { name: 'PGVECTOR_SCHEMA', description: 'PgVector PostgreSQL schema for embeddings table', example: 'nike_products_66k', required: false },
    // MongoDB (optional)
    { name: 'MONGODB_ENABLED', description: 'Enable MongoDB as additional data store', example: 'false', required: false },
    { name: 'MONGODB_HOST', description: 'MongoDB host', example: 'localhost', required: false },
    { name: 'MONGODB_PORT', description: 'MongoDB port', example: '27017', required: false },
    { name: 'MONGODB_DB', description: 'MongoDB database name (dataset-specific)', example: 'nike_products_66k', required: false },
    { name: 'MONGODB_COLLECTION', description: 'MongoDB collection name', example: 'products', required: false },
    // Embedding server
    { name: 'EMBEDDING_SERVER', description: 'Embedding inference server type', example: 'ollama', required: true },
    { name: 'EMBEDDING_MODEL', description: 'Embedding model name', example: 'nomic-embed-text', required: true },
    { name: 'EMBEDDING_URL', description: 'Embedding API endpoint URL', example: 'http://localhost:11434/api/embeddings', required: true },
    { name: 'EMBEDDING_DIMENSION', description: 'Embedding vector dimension', example: '768', required: true },
    // Workflows Service
    { name: 'WORKFLOWS_SERVICE_URL', description: 'Workflows Service URL for wf_exec_log API', example: 'http://localhost:8004', required: true },
  ];

  toggleSyncSettings(): void {
    this.syncSettingsExpanded = !this.syncSettingsExpanded;
  }

  syncNow(): void {
    this.syncStatus = 'syncing';
    // TODO: call POST /settings with purpose=airflow_secrets_sync via MasterData API
    setTimeout(() => {
      this.syncStatus = 'success';
      this.lastSyncTime = new Date().toLocaleString();
    }, 2000);
  }
}
