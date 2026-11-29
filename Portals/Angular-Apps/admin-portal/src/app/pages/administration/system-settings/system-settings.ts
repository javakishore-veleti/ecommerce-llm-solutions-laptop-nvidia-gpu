import { Component, OnInit } from '@angular/core';
import { Router } from '@angular/router';
import { NgClass, DatePipe } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { LucideAngularModule } from 'lucide-angular';
import {
  Settings,
  Search,
  ChevronDown,
  ChevronRight,
  Clock,
  Filter,
  RefreshCw,
  Eye,
} from 'lucide-angular';

interface SettingsRow {
  id: string;
  purpose: string;
  source: string;
  target: string;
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
  selector: 'app-admin-system-settings',
  standalone: true,
  imports: [LucideAngularModule, NgClass, FormsModule, DatePipe],
  templateUrl: './system-settings.html',
  styleUrl: './system-settings.scss',
})
export class SystemSettingsComponent implements OnInit {
  readonly Settings = Settings;
  readonly Search = Search;
  readonly ChevronDown = ChevronDown;
  readonly ChevronRight = ChevronRight;
  readonly Clock = Clock;
  readonly Filter = Filter;
  readonly RefreshCw = RefreshCw;
  readonly Eye = Eye;

  searchExpanded = false;

  // Search criteria
  purposeSearch = '';
  statusFilter = '';
  createdOnFrom = '';
  createdOnTo = '';
  updatedOnFrom = '';
  updatedOnTo = '';
  latestStatusDtFrom = '';
  latestStatusDtTo = '';

  knownPurposes: string[] = [
    'airflow_secrets_sync',
    'airflow_variables_sync',
    'chromadb_collection_create',
    'pgvector_schema_create',
    'dataset_download',
    'embedding_generation',
  ];
  filteredPurposes: string[] = [];
  showPurposeDropdown = false;

  allRows: SettingsRow[] = [];
  filteredRows: SettingsRow[] = [];

  constructor(private router: Router) {}

  ngOnInit(): void {
    this.loadMockData();
    this.filteredRows = [...this.allRows];
  }

  toggleSearch(): void {
    this.searchExpanded = !this.searchExpanded;
  }

  onPurposeInput(): void {
    const q = this.purposeSearch.toLowerCase().trim();
    this.filteredPurposes = q
      ? this.knownPurposes.filter(p => p.toLowerCase().includes(q))
      : [...this.knownPurposes];
    this.showPurposeDropdown = this.filteredPurposes.length > 0;
  }

  selectPurpose(purpose: string): void {
    this.purposeSearch = purpose;
    this.showPurposeDropdown = false;
  }

  hidePurposeDropdown(): void {
    setTimeout(() => (this.showPurposeDropdown = false), 200);
  }

  applySearch(): void {
    this.filteredRows = this.allRows.filter(row => {
      if (this.purposeSearch && !row.purpose.toLowerCase().includes(this.purposeSearch.toLowerCase())) return false;
      if (this.statusFilter && row.status !== this.statusFilter) return false;
      if (this.createdOnFrom && row.created_on < this.createdOnFrom) return false;
      if (this.createdOnTo && row.created_on > this.createdOnTo) return false;
      if (this.updatedOnFrom && row.updated_on < this.updatedOnFrom) return false;
      if (this.updatedOnTo && row.updated_on > this.updatedOnTo) return false;
      if (this.latestStatusDtFrom && row.latest_status_dt < this.latestStatusDtFrom) return false;
      if (this.latestStatusDtTo && row.latest_status_dt > this.latestStatusDtTo) return false;
      return true;
    });
  }

  clearSearch(): void {
    this.purposeSearch = '';
    this.statusFilter = '';
    this.createdOnFrom = '';
    this.createdOnTo = '';
    this.updatedOnFrom = '';
    this.updatedOnTo = '';
    this.latestStatusDtFrom = '';
    this.latestStatusDtTo = '';
    this.filteredRows = [...this.allRows];
  }

  viewDetail(id: string): void {
    this.router.navigate(['/administration/system-settings', id]);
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

  private loadMockData(): void {
    this.allRows = [
      {
        id: 'set-001',
        purpose: 'airflow_secrets_sync',
        source: '.env',
        target: 'Apache Airflow Secrets',
        status: 'success',
        latest_status: 'success',
        latest_status_dt: '2026-11-29T10:15:00Z',
        first_status_dt: '2026-11-29T10:14:30Z',
        created_on: '2026-11-29T10:14:30Z',
        updated_on: '2026-11-29T10:15:00Z',
        created_by: 'system',
        updated_by: 'system',
      },
      {
        id: 'set-002',
        purpose: 'airflow_variables_sync',
        source: '.env',
        target: 'Apache Airflow Variables',
        status: 'success',
        latest_status: 'success',
        latest_status_dt: '2026-11-29T10:16:00Z',
        first_status_dt: '2026-11-29T10:15:30Z',
        created_on: '2026-11-29T10:15:30Z',
        updated_on: '2026-11-29T10:16:00Z',
        created_by: 'system',
        updated_by: 'system',
      },
      {
        id: 'set-003',
        purpose: 'chromadb_collection_create',
        source: 'MasterData PostgreSQL',
        target: 'ChromaDB collection: nike_products',
        status: 'success',
        latest_status: 'success',
        latest_status_dt: '2026-11-28T14:30:00Z',
        first_status_dt: '2026-11-28T14:28:00Z',
        created_on: '2026-11-28T14:28:00Z',
        updated_on: '2026-11-28T14:30:00Z',
        created_by: 'airflow',
        updated_by: 'airflow',
      },
      {
        id: 'set-004',
        purpose: 'pgvector_schema_create',
        source: 'MasterData PostgreSQL',
        target: 'PgVector: nike_product_embeddings table',
        status: 'failed',
        latest_status: 'failed',
        latest_status_dt: '2026-11-28T14:35:00Z',
        first_status_dt: '2026-11-28T14:33:00Z',
        created_on: '2026-11-28T14:33:00Z',
        updated_on: '2026-11-28T14:35:00Z',
        created_by: 'airflow',
        updated_by: 'airflow',
      },
      {
        id: 'set-005',
        purpose: 'dataset_download',
        source: 'HuggingFace',
        target: '~/runtime_data/datasets/NikeProducts/',
        status: 'success',
        latest_status: 'success',
        latest_status_dt: '2026-11-27T09:00:00Z',
        first_status_dt: '2026-11-27T08:55:00Z',
        created_on: '2026-11-27T08:55:00Z',
        updated_on: '2026-11-27T09:00:00Z',
        created_by: 'airflow',
        updated_by: 'airflow',
      },
      {
        id: 'set-006',
        purpose: 'embedding_generation',
        source: 'nike_sizes table (PostgreSQL)',
        target: 'ChromaDB collection: nike_products',
        status: 'running',
        latest_status: 'running',
        latest_status_dt: '2026-11-29T11:00:00Z',
        first_status_dt: '2026-11-29T10:45:00Z',
        created_on: '2026-11-29T10:45:00Z',
        updated_on: '2026-11-29T11:00:00Z',
        created_by: 'airflow',
        updated_by: 'airflow',
      },
    ];
  }
}
