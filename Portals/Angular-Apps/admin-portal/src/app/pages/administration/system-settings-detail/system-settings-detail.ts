import { Component, OnInit } from '@angular/core';
import { ActivatedRoute, Router } from '@angular/router';
import { NgClass, DatePipe } from '@angular/common';
import { LucideAngularModule } from 'lucide-angular';
import {
  Settings,
  ArrowLeft,
  Clock,
  User,
  FileText,
  CheckCircle,
  XCircle,
  Loader,
} from 'lucide-angular';

interface SettingsDetail {
  id: string;
  purpose: string;
  source: string;
  target: string;
  optional_fields: Record<string, string>;
  status: string;
  latest_status: string;
  latest_status_dt: string;
  first_status_dt: string;
  created_on: string;
  updated_on: string;
  created_by: string;
  updated_by: string;
}

@Component({
  selector: 'app-admin-system-settings-detail',
  standalone: true,
  imports: [LucideAngularModule, NgClass, DatePipe],
  templateUrl: './system-settings-detail.html',
  styleUrl: './system-settings-detail.scss',
})
export class SystemSettingsDetailComponent implements OnInit {
  readonly Settings = Settings;
  readonly ArrowLeft = ArrowLeft;
  readonly Clock = Clock;
  readonly User = User;
  readonly FileText = FileText;
  readonly CheckCircle = CheckCircle;
  readonly XCircle = XCircle;
  readonly Loader = Loader;

  settingsId = '';
  detail: SettingsDetail | null = null;

  constructor(
    private route: ActivatedRoute,
    private router: Router,
  ) {}

  ngOnInit(): void {
    this.settingsId = this.route.snapshot.paramMap.get('id') ?? '';
    this.loadDetail();
  }

  goBack(): void {
    this.router.navigate(['/administration/system-settings']);
  }

  getStatusColor(status: string): string {
    switch (status) {
      case 'success': return 'bg-emerald-50 text-emerald-700 border-emerald-200';
      case 'failed': return 'bg-red-50 text-red-700 border-red-200';
      case 'running': return 'bg-blue-50 text-blue-700 border-blue-200';
      case 'pending': return 'bg-amber-50 text-amber-700 border-amber-200';
      default: return 'bg-slate-100 text-slate-600 border-slate-200';
    }
  }

  getOptionalFieldEntries(): { key: string; value: string }[] {
    if (!this.detail?.optional_fields) return [];
    return Object.entries(this.detail.optional_fields).map(([key, value]) => ({ key, value }));
  }

  private loadDetail(): void {
    const mockData: Record<string, SettingsDetail> = {
      'set-001': {
        id: 'set-001',
        purpose: 'airflow_secrets_sync',
        source: '.env',
        target: 'Apache Airflow Secrets',
        optional_fields: {
          variables_synced: '18',
          secrets_synced: '4',
          airflow_host: 'localhost:8080',
        },
        status: 'success',
        latest_status: 'success',
        latest_status_dt: '2026-11-29T10:15:00Z',
        first_status_dt: '2026-11-29T10:14:30Z',
        created_on: '2026-11-29T10:14:30Z',
        updated_on: '2026-11-29T10:15:00Z',
        created_by: 'system',
        updated_by: 'system',
      },
      'set-002': {
        id: 'set-002',
        purpose: 'airflow_variables_sync',
        source: '.env',
        target: 'Apache Airflow Variables',
        optional_fields: {
          variables_synced: '14',
          airflow_host: 'localhost:8080',
        },
        status: 'success',
        latest_status: 'success',
        latest_status_dt: '2026-11-29T10:16:00Z',
        first_status_dt: '2026-11-29T10:15:30Z',
        created_on: '2026-11-29T10:15:30Z',
        updated_on: '2026-11-29T10:16:00Z',
        created_by: 'system',
        updated_by: 'system',
      },
      'set-003': {
        id: 'set-003',
        purpose: 'chromadb_collection_create',
        source: 'MasterData PostgreSQL',
        target: 'ChromaDB collection: nike_products',
        optional_fields: {
          collection_name: 'nike_products',
          metadata_fields: 'style_color, product_name, country, price, currency, stock_level',
          embedding_model: 'nomic-embed-text',
        },
        status: 'success',
        latest_status: 'success',
        latest_status_dt: '2026-11-28T14:30:00Z',
        first_status_dt: '2026-11-28T14:28:00Z',
        created_on: '2026-11-28T14:28:00Z',
        updated_on: '2026-11-28T14:30:00Z',
        created_by: 'airflow',
        updated_by: 'airflow',
      },
      'set-004': {
        id: 'set-004',
        purpose: 'pgvector_schema_create',
        source: 'MasterData PostgreSQL',
        target: 'PgVector: nike_product_embeddings table',
        optional_fields: {
          table_name: 'nike_product_embeddings',
          vector_dimensions: '768',
          error_detail: 'PgVector extension not installed on target database',
        },
        status: 'failed',
        latest_status: 'failed',
        latest_status_dt: '2026-11-28T14:35:00Z',
        first_status_dt: '2026-11-28T14:33:00Z',
        created_on: '2026-11-28T14:33:00Z',
        updated_on: '2026-11-28T14:35:00Z',
        created_by: 'airflow',
        updated_by: 'airflow',
      },
      'set-005': {
        id: 'set-005',
        purpose: 'dataset_download',
        source: 'HuggingFace',
        target: '~/runtime_data/datasets/NikeProducts/',
        optional_fields: {
          dataset_name: 'Nike Products Sizes Sample',
          file_name: 'nike_sample_sizes_2026-11-13.csv',
          row_count: '66431',
          file_hash: 'sha256:abc123...',
        },
        status: 'success',
        latest_status: 'success',
        latest_status_dt: '2026-11-27T09:00:00Z',
        first_status_dt: '2026-11-27T08:55:00Z',
        created_on: '2026-11-27T08:55:00Z',
        updated_on: '2026-11-27T09:00:00Z',
        created_by: 'airflow',
        updated_by: 'airflow',
      },
      'set-006': {
        id: 'set-006',
        purpose: 'embedding_generation',
        source: 'nike_sizes table (PostgreSQL)',
        target: 'ChromaDB collection: nike_products',
        optional_fields: {
          embedding_model: 'nomic-embed-text',
          batch_size: '500',
          rows_processed: '42000',
          rows_total: '66431',
        },
        status: 'running',
        latest_status: 'running',
        latest_status_dt: '2026-11-29T11:00:00Z',
        first_status_dt: '2026-11-29T10:45:00Z',
        created_on: '2026-11-29T10:45:00Z',
        updated_on: '2026-11-29T11:00:00Z',
        created_by: 'airflow',
        updated_by: 'airflow',
      },
    };

    this.detail = mockData[this.settingsId] ?? null;
  }
}
