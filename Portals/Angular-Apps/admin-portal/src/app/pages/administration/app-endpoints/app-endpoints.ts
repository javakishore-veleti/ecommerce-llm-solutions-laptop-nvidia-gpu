import { Component, OnInit, ChangeDetectorRef } from '@angular/core';
import { Router } from '@angular/router';
import { NgClass } from '@angular/common';
import { LucideAngularModule } from 'lucide-angular';
import {
  Server,
  Search,
  ChevronDown,
  ChevronUp,
  ChevronLeft,
  ChevronRight,
  ArrowUpDown,
  Filter,
  RefreshCw,
  Eye,
} from 'lucide-angular';
import { MasterDataService, AppEndPointDefRecord } from '../../../services/masterdata';

type SortDir = 'asc' | 'desc' | null;

@Component({
  selector: 'app-admin-app-endpoints',
  standalone: true,
  imports: [LucideAngularModule, NgClass],
  templateUrl: './app-endpoints.html',
  styleUrl: './app-endpoints.scss',
})
export class AppEndpointsComponent implements OnInit {
  readonly Server = Server;
  readonly Search = Search;
  readonly ChevronDown = ChevronDown;
  readonly ChevronUp = ChevronUp;
  readonly ChevronLeft = ChevronLeft;
  readonly ChevronRight = ChevronRight;
  readonly ArrowUpDown = ArrowUpDown;
  readonly Filter = Filter;
  readonly RefreshCw = RefreshCw;
  readonly Eye = Eye;

  searchExpanded = false;
  loading = false;
  errorMessage = '';

  searchName = '';
  searchCategory = '';
  searchEndPointType = '';
  searchUpdatedFrom = '';
  searchUpdatedTo = '';
  searchCreatedFrom = '';
  searchCreatedTo = '';

  sortColumn: string | null = 'updated_at';
  sortDir: SortDir = 'desc';

  pageSize = 15;
  currentPage = 1;

  columns = [
    { key: 'id', label: 'ID' },
    { key: 'name', label: 'Name' },
    { key: 'end_point_type', label: 'Type' },
    { key: 'category', label: 'Category' },
    { key: 'sub_category', label: 'Sub Category' },
    { key: 'primary_tag', label: 'Tag' },
    { key: 'updated_at', label: 'Updated At' },
    { key: 'created_at', label: 'Created At' },
  ];

  allRows: AppEndPointDefRecord[] = [];

  constructor(
    private masterDataService: MasterDataService,
    private cdr: ChangeDetectorRef,
    private router: Router,
  ) {}

  ngOnInit(): void {
    this.fetchData();
  }

  get filteredRows(): AppEndPointDefRecord[] {
    let result = this.allRows;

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

  get pagedRows(): AppEndPointDefRecord[] {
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
    this.fetchData();
  }

  clearSearch(): void {
    this.searchName = '';
    this.searchCategory = '';
    this.searchEndPointType = '';
    this.searchUpdatedFrom = '';
    this.searchUpdatedTo = '';
    this.searchCreatedFrom = '';
    this.searchCreatedTo = '';
    this.currentPage = 1;
    this.fetchData();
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

  viewDetail(id: number): void {
    this.router.navigate(['/administration/app-endpoints', id]);
  }

  typeClass(type: string): string {
    switch (type) {
      case 'local_file_system': return 'bg-emerald-100 text-emerald-700 border-emerald-200';
      case 'partner_api': return 'bg-blue-100 text-blue-700 border-blue-200';
      case 'aws_s3': return 'bg-amber-100 text-amber-700 border-amber-200';
      case 'azure_blob': return 'bg-indigo-100 text-indigo-700 border-indigo-200';
      case 'gcp_blob': return 'bg-red-100 text-red-700 border-red-200';
      default: return 'bg-slate-100 text-slate-600 border-slate-200';
    }
  }

  private fetchData(): void {
    this.loading = true;
    this.errorMessage = '';
    this.masterDataService.getRecentAppEndPointDefs({
      name: this.searchName || undefined,
      category: this.searchCategory || undefined,
      end_point_type: this.searchEndPointType || undefined,
      updated_at_from: this.searchUpdatedFrom || undefined,
      updated_at_to: this.searchUpdatedTo || undefined,
      created_at_from: this.searchCreatedFrom || undefined,
      created_at_to: this.searchCreatedTo || undefined,
      limit: 100,
    }).subscribe({
      next: (resp) => {
        this.allRows = resp.endpoints || [];
        this.loading = false;
        this.cdr.detectChanges();
      },
      error: (err) => {
        this.errorMessage = err?.error?.detail || 'Failed to load app endpoints. Is the MasterData Service running?';
        this.allRows = [];
        this.loading = false;
        this.cdr.detectChanges();
      },
    });
  }
}
