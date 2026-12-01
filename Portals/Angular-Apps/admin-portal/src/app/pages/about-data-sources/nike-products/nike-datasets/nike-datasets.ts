import { Component, OnInit, ChangeDetectorRef } from '@angular/core';
import { Router } from '@angular/router';
import { NgClass, DecimalPipe } from '@angular/common';
import { LucideAngularModule } from 'lucide-angular';
import {
  HardDrive,
  Search,
  ChevronDown,
  ChevronUp,
  ChevronLeft,
  ChevronRight,
  ArrowUpDown,
  Filter,
  RefreshCw,
} from 'lucide-angular';
import { MasterDataService, DatasetRecord } from '../../../../services/masterdata';

type SortDir = 'asc' | 'desc' | null;

@Component({
  selector: 'app-ds-nike-datasets',
  standalone: true,
  imports: [LucideAngularModule, NgClass, DecimalPipe],
  templateUrl: './nike-datasets.html',
  styleUrl: './nike-datasets.scss',
})
export class NikeDatasetsComponent implements OnInit {
  readonly HardDrive = HardDrive;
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

  searchName = '';
  searchStatus = '';

  sortColumn: string | null = 'updated_at';
  sortDir: SortDir = 'desc';

  pageSize = 15;
  currentPage = 1;

  columns = [
    { key: 'id', label: 'ID' },
    { key: 'display_name', label: 'Name' },
    { key: 'category', label: 'Category' },
    { key: 'status', label: 'Status' },
    { key: 'total_rows', label: 'Rows' },
    { key: 'source_endpoint_name', label: 'Source' },
    { key: 'destination_endpoint_name', label: 'Destination' },
    { key: 'updated_at', label: 'Updated At' },
  ];

  allRows: DatasetRecord[] = [];

  constructor(
    private masterDataService: MasterDataService,
    private cdr: ChangeDetectorRef,
    private router: Router,
  ) {}

  ngOnInit(): void {
    this.fetchData();
  }

  get filteredRows(): DatasetRecord[] {
    let result = this.allRows;

    if (this.searchName) {
      const q = this.searchName.toLowerCase();
      result = result.filter(r => r.display_name?.toLowerCase().includes(q) || r.name?.toLowerCase().includes(q));
    }
    if (this.searchStatus) {
      result = result.filter(r => r.status === this.searchStatus);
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

  get pagedRows(): DatasetRecord[] {
    const start = (this.currentPage - 1) * this.pageSize;
    return this.filteredRows.slice(start, start + this.pageSize);
  }

  get totalPages(): number {
    return Math.max(1, Math.ceil(this.filteredRows.length / this.pageSize));
  }

  toggleSearch(): void {
    this.searchExpanded = !this.searchExpanded;
  }

  applySearch(): void {
    this.currentPage = 1;
  }

  clearSearch(): void {
    this.searchName = '';
    this.searchStatus = '';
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

  viewDetail(datasetName: string): void {
    this.router.navigate(['/about-data-sources/nike-products/airflow-dags'], { queryParams: { dataset: datasetName } });
  }

  statusClass(status: string): string {
    switch (status) {
      case 'active': return 'bg-emerald-100 text-emerald-700 border-emerald-200';
      case 'inactive': return 'bg-slate-100 text-slate-600 border-slate-200';
      case 'processing': return 'bg-blue-100 text-blue-700 border-blue-200';
      default: return 'bg-slate-100 text-slate-600 border-slate-200';
    }
  }

  private fetchData(): void {
    this.loading = true;
    this.errorMessage = '';
    this.masterDataService.getDatasets('Nike Products').subscribe({
      next: (resp) => {
        this.allRows = resp.datasets || [];
        this.loading = false;
        this.cdr.detectChanges();
      },
      error: (err) => {
        this.errorMessage = err?.error?.detail || 'Failed to load Nike datasets. Is the MasterData Service running?';
        this.allRows = [];
        this.loading = false;
        this.cdr.detectChanges();
      },
    });
  }
}
