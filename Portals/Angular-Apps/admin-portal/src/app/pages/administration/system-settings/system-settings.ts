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
import { SettingsService, SettingsRecord } from '../../../services/settings';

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
  loading = false;
  errorMessage = '';

  // Search criteria
  purposeSearch = '';
  statusFilter = '';
  createdOnFrom = '';
  createdOnTo = '';
  updatedOnFrom = '';
  updatedOnTo = '';
  latestStatusDtFrom = '';
  latestStatusDtTo = '';

  knownPurposes: string[] = [];
  filteredPurposes: string[] = [];
  showPurposeDropdown = false;

  allRows: SettingsRecord[] = [];
  filteredRows: SettingsRecord[] = [];

  constructor(
    private router: Router,
    private settingsService: SettingsService,
  ) {}

  ngOnInit(): void {
    this.fetchSettings();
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
    this.fetchSettings();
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
    this.fetchSettings();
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

  private fetchSettings(): void {
    this.loading = true;
    this.errorMessage = '';
    this.settingsService.getRecentSettings({
      purpose: this.purposeSearch || undefined,
      status: this.statusFilter || undefined,
      created_on_from: this.createdOnFrom || undefined,
      created_on_to: this.createdOnTo || undefined,
      updated_on_from: this.updatedOnFrom || undefined,
      updated_on_to: this.updatedOnTo || undefined,
      latest_status_dt_from: this.latestStatusDtFrom || undefined,
      latest_status_dt_to: this.latestStatusDtTo || undefined,
    }).subscribe({
      next: (resp) => {
        this.allRows = resp.settings || [];
        this.filteredRows = [...this.allRows];
        if (resp.purposes?.length) {
          this.knownPurposes = resp.purposes;
        }
        this.loading = false;
      },
      error: (err) => {
        this.errorMessage = err?.error?.detail || 'Failed to load settings. Is the MasterData Service running?';
        this.allRows = [];
        this.filteredRows = [];
        this.loading = false;
      },
    });
  }
}
