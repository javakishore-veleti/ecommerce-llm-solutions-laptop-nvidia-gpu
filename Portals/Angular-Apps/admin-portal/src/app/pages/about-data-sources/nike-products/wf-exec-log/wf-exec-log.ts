import { Component } from '@angular/core';
import { NgClass } from '@angular/common';
import { LucideAngularModule } from 'lucide-angular';
import {
  Play,
  Search,
  ChevronDown,
  ChevronUp,
  ChevronLeft,
  ChevronRight,
  ArrowUpDown,
  Filter,
  RefreshCw,
} from 'lucide-angular';

interface WfExecLog {
  id: number;
  wf_id: string;
  wf_engine: string;
  dataset_category: string;
  dataset_sub_category: string;
  started_at: string;
  final_status_dt: string;
  final_status: string;
  status: string;
  purpose: string;
}

type SortDir = 'asc' | 'desc' | null;

@Component({
  selector: 'app-ds-nike-wf-exec-log',
  standalone: true,
  imports: [LucideAngularModule, NgClass],
  templateUrl: './wf-exec-log.html',
  styleUrl: './wf-exec-log.scss',
})
export class NikeWfExecLogComponent {
  readonly Play = Play;
  readonly Search = Search;
  readonly ChevronDown = ChevronDown;
  readonly ChevronUp = ChevronUp;
  readonly ChevronLeft = ChevronLeft;
  readonly ChevronRight = ChevronRight;
  readonly ArrowUpDown = ArrowUpDown;
  readonly Filter = Filter;
  readonly RefreshCw = RefreshCw;

  searchExpanded = false;

  // Search criteria
  searchWfId = '';
  searchStatus = '';
  searchSubCategory = '';
  searchPurpose = '';

  // Sorting
  sortColumn: string | null = 'started_at';
  sortDir: SortDir = 'desc';

  // Pagination
  pageSize = 15;
  currentPage = 1;

  // Columns
  columns = [
    { key: 'id', label: 'ID' },
    { key: 'wf_id', label: 'DAG ID' },
    { key: 'dataset_sub_category', label: 'Sub Category' },
    { key: 'purpose', label: 'Purpose' },
    { key: 'status', label: 'Status' },
    { key: 'final_status', label: 'Final Status' },
    { key: 'wf_engine', label: 'Engine' },
    { key: 'started_at', label: 'Started At' },
    { key: 'final_status_dt', label: 'Completed At' },
  ];

  // Mock data — all Nike Products category
  allLogs: WfExecLog[] = [
    { id: 1, wf_id: 'nike_sizes_66k_download_dag', wf_engine: 'airflow', dataset_category: 'Nike Products', dataset_sub_category: 'Nike Sizes 66K', started_at: '2026-11-29T05:00:00', final_status_dt: '2026-11-29T05:02:30', final_status: 'completed', status: 'completed', purpose: 'download_nike_sizes_66k_csv' },
    { id: 2, wf_id: 'nike_sizes_66k_postgres_ingest_dag', wf_engine: 'airflow', dataset_category: 'Nike Products', dataset_sub_category: 'Nike Sizes 66K', started_at: '2026-11-29T05:03:00', final_status_dt: '2026-11-29T05:08:15', final_status: 'completed', status: 'completed', purpose: 'ingest_nike_sizes_66k_postgres' },
    { id: 3, wf_id: 'nike_sizes_66k_chromadb_collection_dag', wf_engine: 'airflow', dataset_category: 'Nike Products', dataset_sub_category: 'Nike Sizes 66K', started_at: '2026-11-29T05:09:00', final_status_dt: '2026-11-29T05:09:45', final_status: 'completed', status: 'completed', purpose: 'create_chromadb_collection_nike_sizes_66k' },
    { id: 4, wf_id: 'nike_sizes_66k_chromadb_embeddings_dag', wf_engine: 'airflow', dataset_category: 'Nike Products', dataset_sub_category: 'Nike Sizes 66K', started_at: '2026-11-29T05:10:00', final_status_dt: '2026-11-29T05:35:00', final_status: 'completed', status: 'completed', purpose: 'generate_chromadb_embeddings_nike_sizes_66k' },
    { id: 5, wf_id: 'nike_sizes_66k_pgvector_embeddings_dag', wf_engine: 'airflow', dataset_category: 'Nike Products', dataset_sub_category: 'Nike Sizes 66K', started_at: '2026-11-29T05:09:00', final_status_dt: '2026-11-29T05:40:00', final_status: 'completed', status: 'completed', purpose: 'generate_pgvector_embeddings_nike_sizes_66k' },
    { id: 6, wf_id: 'nike_sizes_66k_download_dag', wf_engine: 'airflow', dataset_category: 'Nike Products', dataset_sub_category: 'Nike Sizes 66K', started_at: '2026-11-28T10:00:00', final_status_dt: '2026-11-28T10:02:00', final_status: 'completed', status: 'completed', purpose: 'download_nike_sizes_66k_csv' },
    { id: 7, wf_id: 'nike_sizes_66k_postgres_ingest_dag', wf_engine: 'airflow', dataset_category: 'Nike Products', dataset_sub_category: 'Nike Sizes 66K', started_at: '2026-11-28T10:03:00', final_status_dt: '', final_status: 'failed', status: 'failed', purpose: 'ingest_nike_sizes_66k_postgres' },
    { id: 8, wf_id: 'nike_sizes_66k_chromadb_embeddings_dag', wf_engine: 'airflow', dataset_category: 'Nike Products', dataset_sub_category: 'Nike Sizes 66K', started_at: '2026-11-27T08:00:00', final_status_dt: '', final_status: '', status: 'running', purpose: 'generate_chromadb_embeddings_nike_sizes_66k' },
  ];

  get filteredLogs(): WfExecLog[] {
    let result = this.allLogs;

    if (this.searchWfId) {
      const q = this.searchWfId.toLowerCase();
      result = result.filter(l => l.wf_id.toLowerCase().includes(q));
    }
    if (this.searchStatus) {
      result = result.filter(l => l.status === this.searchStatus || l.final_status === this.searchStatus);
    }
    if (this.searchSubCategory) {
      const q = this.searchSubCategory.toLowerCase();
      result = result.filter(l => l.dataset_sub_category.toLowerCase().includes(q));
    }
    if (this.searchPurpose) {
      const q = this.searchPurpose.toLowerCase();
      result = result.filter(l => l.purpose.toLowerCase().includes(q));
    }

    if (this.sortColumn && this.sortDir) {
      const col = this.sortColumn;
      const dir = this.sortDir === 'asc' ? 1 : -1;
      result = [...result].sort((a, b) => {
        const aVal = (a as any)[col] ?? '';
        const bVal = (b as any)[col] ?? '';
        if (typeof aVal === 'number' && typeof bVal === 'number') return (aVal - bVal) * dir;
        return String(aVal).localeCompare(String(bVal)) * dir;
      });
    }

    return result;
  }

  get pagedLogs(): WfExecLog[] {
    const start = (this.currentPage - 1) * this.pageSize;
    return this.filteredLogs.slice(start, start + this.pageSize);
  }

  get totalPages(): number {
    return Math.max(1, Math.ceil(this.filteredLogs.length / this.pageSize));
  }

  toggleSearch(): void {
    this.searchExpanded = !this.searchExpanded;
  }

  clearSearch(): void {
    this.searchWfId = '';
    this.searchStatus = '';
    this.searchSubCategory = '';
    this.searchPurpose = '';
    this.currentPage = 1;
  }

  applySearch(): void {
    this.currentPage = 1;
  }

  toggleSort(column: string): void {
    if (this.sortColumn === column) {
      this.sortDir = this.sortDir === 'asc' ? 'desc' : this.sortDir === 'desc' ? null : 'asc';
      if (!this.sortDir) this.sortColumn = null;
    } else {
      this.sortColumn = column;
      this.sortDir = 'asc';
    }
  }

  goToPage(page: number): void {
    if (page >= 1 && page <= this.totalPages) {
      this.currentPage = page;
    }
  }

  statusClass(status: string): string {
    switch (status) {
      case 'completed': return 'bg-emerald-100 text-emerald-700 border-emerald-200';
      case 'failed': return 'bg-red-100 text-red-700 border-red-200';
      case 'running': return 'bg-blue-100 text-blue-700 border-blue-200';
      default: return 'bg-slate-100 text-slate-600 border-slate-200';
    }
  }
}
