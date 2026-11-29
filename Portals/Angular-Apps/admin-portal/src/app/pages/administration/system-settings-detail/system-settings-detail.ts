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
import { SettingsService, SettingsRecord } from '../../../services/settings';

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
  detail: SettingsRecord | null = null;
  loading = false;
  errorMessage = '';

  constructor(
    private route: ActivatedRoute,
    private router: Router,
    private settingsService: SettingsService,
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
    this.loading = true;
    this.errorMessage = '';
    this.settingsService.getSettingsById(this.settingsId).subscribe({
      next: (data) => {
        this.detail = data;
        this.loading = false;
      },
      error: (err) => {
        this.errorMessage = err?.error?.detail || 'Failed to load settings detail. Is the MasterData Service running?';
        this.detail = null;
        this.loading = false;
      },
    });
  }
}
