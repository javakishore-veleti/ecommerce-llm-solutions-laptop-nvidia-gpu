import { Component, OnInit, ChangeDetectorRef } from '@angular/core';
import { Router } from '@angular/router';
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
import { WorkflowService, WfExecLogRecord } from '../../../../services/workflow';

type SortDir = 'asc' | 'desc' | null;

@Component({
  selector: 'app-ds-nike-wf-exec-log',
  standalone: true,
  imports: [LucideAngularModule, NgClass],
  templateUrl: './wf-exec-log.html',
  styleUrl: './wf-exec-log.scss',
})
export class NikeWfExecLogComponent implements OnInit {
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
  loading = false;
  errorMessage = '';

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

  allLogs: WfExecLogRecord[] = [];

  constructor(private workflowService: WorkflowService, private cdr: ChangeDetectorRef, private router: Router) {}

  viewDetail(logId: number): void {
    this.router.navigate(['/about-data-sources/nike-products/wf-exec-log', logId]);
  }

  ngOnInit(): void {
    this.fetchLogs();
  }

  get filteredLogs(): WfExecLogRecord[] {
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
      result = result.filter(l => l.dataset_sub_category?.toLowerCase().includes(q));
    }
    if (this.searchPurpose) {
      const q = this.searchPurpose.toLowerCase();
      result = result.filter(l => l.purpose?.toLowerCase().includes(q));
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

  get pagedLogs(): WfExecLogRecord[] {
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
    this.fetchLogs();
  }

  applySearch(): void {
    this.currentPage = 1;
    this.fetchLogs();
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

  private fetchLogs(): void {
    this.loading = true;
    this.errorMessage = '';
    this.workflowService.getRecentWfExecLogs({
      dataset_category: 'Nike Products',
      wf_id: this.searchWfId || undefined,
      status: this.searchStatus || undefined,
      dataset_sub_category: this.searchSubCategory || undefined,
      limit: 100,
    }).subscribe({
      next: (resp) => {
        this.allLogs = resp.logs || [];
        this.loading = false;
        this.cdr.detectChanges();
      },
      error: (err) => {
        this.errorMessage = err?.error?.detail || 'Failed to load workflow execution logs. Is the Workflows Service running?';
        this.allLogs = [];
        this.loading = false;
        this.cdr.detectChanges();
      },
    });
  }
}
