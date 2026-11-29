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
    { name: 'AIRFLOW_HOME', description: 'Airflow installation directory', example: '~/airflow', required: true },
    { name: 'AIRFLOW__CORE__DAGS_FOLDER', description: 'Path to DAGs folder in this repo', example: './Middleware/DAGS/Apache-Airflow-DAGS', required: true },
    { name: 'DATASETS_BASE_PATH', description: 'Base path for downloaded datasets', example: '~/runtime_data/datasets', required: true },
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

  syncNow(): void {
    this.syncStatus = 'syncing';
    // TODO: call POST /settings with purpose=airflow_secrets_sync via MasterData API
    setTimeout(() => {
      this.syncStatus = 'success';
      this.lastSyncTime = new Date().toLocaleString();
    }, 2000);
  }
}
