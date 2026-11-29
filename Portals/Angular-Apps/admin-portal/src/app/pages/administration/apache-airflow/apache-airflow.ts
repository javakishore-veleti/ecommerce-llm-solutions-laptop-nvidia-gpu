import { Component, OnInit } from '@angular/core';
import { HttpClient } from '@angular/common/http';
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
  Lock,
} from 'lucide-angular';
import { environment } from '../../../../environments/environment';

interface EnvVar {
  name: string;
  description: string;
  example: string;
  required: boolean;
  isSecret: boolean;
  airflowValue?: string | null;
  existsInAirflow?: boolean;
}

@Component({
  selector: 'app-admin-apache-airflow',
  standalone: true,
  imports: [LucideAngularModule],
  templateUrl: './apache-airflow.html',
  styleUrl: './apache-airflow.scss',
})
export class ApacheAirflowComponent implements OnInit {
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
  readonly Lock = Lock;

  syncSettingsExpanded = false;
  syncStatus: 'idle' | 'syncing' | 'success' | 'error' = 'idle';
  lastSyncTime: string | null = null;
  syncError: string | null = null;
  checkingStatus = false;
  airflowReachable: boolean | null = null;
  syncDetails: { key: string; status: string; error?: string }[] = [];

  envVars: EnvVar[] = [
    // Dataset source
    { name: 'NIKE_DATASET_URL', description: 'HuggingFace CSV download URL', example: 'https://huggingface.co/datasets/votiakov/nike-products-sample/resolve/main/nike_sample_sizes_2026-11-13.csv', required: true, isSecret: false },
    { name: 'NIKE_DATASET_LOCAL_DIR', description: 'Local directory for downloaded dataset', example: '~/runtime_data/datasets/NikeProducts/2026-11-13-Dataset', required: true, isSecret: false },
    { name: 'NIKE_DATASET_CSV_PATH', description: 'Full path to the downloaded CSV file', example: '~/runtime_data/datasets/NikeProducts/2026-11-13-Dataset/nike_sample_sizes_2026-11-13.csv', required: true, isSecret: false },
    // PostgreSQL (shared DB, dataset-specific schemas)
    // Hosts use Docker container names since Airflow DAGs run inside Docker
    { name: 'POSTGRES_HOST', description: 'PostgreSQL host (Docker container name)', example: 'local-postgres', required: true, isSecret: false },
    { name: 'POSTGRES_PORT', description: 'PostgreSQL port', example: '5432', required: true, isSecret: false },
    { name: 'POSTGRES_DB', description: 'PostgreSQL database name', example: 'ecommerce_llm', required: true, isSecret: false },
    { name: 'POSTGRES_USER', description: 'PostgreSQL user', example: 'postgres', required: true, isSecret: false },
    { name: 'POSTGRES_PASSWORD', description: 'PostgreSQL password', example: '(from secrets)', required: true, isSecret: true },
    { name: 'POSTGRES_SCHEMA_NIKE_PRODUCTS_66K', description: 'PostgreSQL schema for Nike Products 66K dataset tables', example: 'nike_products_66k', required: true, isSecret: false },
    // ChromaDB
    { name: 'CHROMADB_HOST', description: 'ChromaDB host (Docker container name)', example: 'local-chromadb', required: true, isSecret: false },
    { name: 'CHROMADB_PORT', description: 'ChromaDB server port', example: '8000', required: true, isSecret: false },
    { name: 'NIKE_CHROMADB_COLLECTION', description: 'ChromaDB collection name for Nike 66K embeddings', example: 'nike_products_66k_products', required: true, isSecret: false },
    // PgVector
    { name: 'PGVECTOR_ENABLED', description: 'Enable PgVector embedding storage', example: 'true', required: false, isSecret: false },
    { name: 'PGVECTOR_HOST', description: 'PgVector host (Docker container name, same as POSTGRES_HOST)', example: 'local-postgres', required: false, isSecret: false },
    { name: 'PGVECTOR_PORT', description: 'PgVector PostgreSQL port', example: '5432', required: false, isSecret: false },
    { name: 'PGVECTOR_DB', description: 'PgVector PostgreSQL database', example: 'ecommerce_llm', required: false, isSecret: false },
    { name: 'PGVECTOR_SCHEMA', description: 'PgVector PostgreSQL schema', example: 'nike_products_66k', required: false, isSecret: false },
    // MongoDB (optional)
    { name: 'MONGODB_ENABLED', description: 'Enable MongoDB as additional data store', example: 'false', required: false, isSecret: false },
    { name: 'MONGODB_HOST', description: 'MongoDB host (Docker container name)', example: 'local-mongodb', required: false, isSecret: false },
    { name: 'MONGODB_PORT', description: 'MongoDB port', example: '27017', required: false, isSecret: false },
    { name: 'MONGODB_DB', description: 'MongoDB database name', example: 'nike_products_66k', required: false, isSecret: false },
    { name: 'MONGODB_COLLECTION', description: 'MongoDB collection name', example: 'products', required: false, isSecret: false },
    { name: 'MONGODB_USER', description: 'MongoDB user', example: '', required: false, isSecret: true },
    { name: 'MONGODB_PASSWORD', description: 'MongoDB password', example: '', required: false, isSecret: true },
    // Embedding server (Ollama runs natively on host, not in Docker)
    { name: 'EMBEDDING_SERVER', description: 'Embedding inference server type', example: 'ollama', required: true, isSecret: false },
    { name: 'EMBEDDING_MODEL', description: 'Embedding model name', example: 'nomic-embed-text', required: true, isSecret: false },
    { name: 'EMBEDDING_URL', description: 'Embedding API endpoint (host.docker.internal = host machine from Docker)', example: 'http://host.docker.internal:11434/api/embeddings', required: true, isSecret: false },
    { name: 'EMBEDDING_DIMENSION', description: 'Embedding vector dimension', example: '768', required: true, isSecret: false },
    // Workflows Service (runs on host, not in Docker)
    { name: 'WORKFLOWS_SERVICE_URL', description: 'Workflows Service URL (host.docker.internal = host machine from Docker)', example: 'http://host.docker.internal:8004', required: true, isSecret: false },
  ];

  get variables(): EnvVar[] {
    return this.envVars.filter(v => !v.isSecret);
  }

  get secrets(): EnvVar[] {
    return this.envVars.filter(v => v.isSecret);
  }

  private apiBase = environment.workflowsServiceUrl;

  constructor(private http: HttpClient) {}

  ngOnInit(): void {
    this.checkCurrentValues();
  }

  toggleSyncSettings(): void {
    this.syncSettingsExpanded = !this.syncSettingsExpanded;
  }

  maskSecret(value: string | null | undefined): string {
    if (!value) return '—';
    if (value.length <= 3) return value[0] + '***';
    return value.substring(0, 3) + '***';
  }

  checkCurrentValues(): void {
    this.checkingStatus = true;
    const keys = this.envVars.map(v => v.name);
    this.http.post<{
      variables: { key: string; value: string | null; exists_in_airflow: boolean }[];
      airflow_reachable: boolean;
    }>(`${this.apiBase}/airflow/check-variables`, keys).subscribe({
      next: (resp) => {
        this.airflowReachable = resp.airflow_reachable;
        for (const v of resp.variables) {
          const envVar = this.envVars.find(e => e.name === v.key);
          if (envVar) {
            envVar.existsInAirflow = v.exists_in_airflow;
            envVar.airflowValue = v.value;
          }
        }
        this.checkingStatus = false;
      },
      error: (err) => {
        this.airflowReachable = null;
        this.checkingStatus = false;
      },
    });
  }

  syncNow(): void {
    this.syncStatus = 'syncing';
    this.syncError = null;
    this.syncDetails = [];

    // Build variables map using example values (in real use, these come from .env)
    const variables: Record<string, string> = {};
    for (const v of this.envVars) {
      if (v.example && v.example !== '(from secrets)') {
        variables[v.name] = v.example;
      }
    }

    this.http.post<{
      synced: number;
      failed: number;
      details: { key: string; status: string; error?: string }[];
    }>(`${this.apiBase}/airflow/sync-variables`, { variables }).subscribe({
      next: (resp) => {
        this.syncDetails = resp.details;
        if (resp.failed === 0) {
          this.syncStatus = 'success';
        } else {
          this.syncStatus = 'error';
          this.syncError = `${resp.failed} variable(s) failed to sync`;
        }
        this.lastSyncTime = new Date().toLocaleString();
        this.checkCurrentValues();
      },
      error: (err) => {
        this.syncStatus = 'error';
        this.syncError = err.message || 'Failed to reach Workflows Service';
      },
    });
  }
}
