import { Component, OnInit, ChangeDetectorRef } from '@angular/core';
import { ActivatedRoute, Router } from '@angular/router';
import { NgClass, KeyValuePipe } from '@angular/common';
import { LucideAngularModule } from 'lucide-angular';
import {
  ArrowLeft,
  Play,
  Clock,
  CheckCircle,
  XCircle,
  FileText,
  Database,
  MessageSquare,
} from 'lucide-angular';
import { WorkflowService, WfExecLogRecord } from '../../../../services/workflow';

@Component({
  selector: 'app-ds-nike-wf-exec-log-detail',
  standalone: true,
  imports: [LucideAngularModule, NgClass, KeyValuePipe],
  templateUrl: './wf-exec-log-detail.html',
  styleUrl: './wf-exec-log-detail.scss',
})
export class NikeWfExecLogDetailComponent implements OnInit {
  readonly ArrowLeft = ArrowLeft;
  readonly Play = Play;
  readonly Clock = Clock;
  readonly CheckCircle = CheckCircle;
  readonly XCircle = XCircle;
  readonly FileText = FileText;
  readonly Database = Database;
  readonly MessageSquare = MessageSquare;

  logId = 0;
  detail: WfExecLogRecord | null = null;
  loading = false;
  errorMessage = '';

  constructor(
    private route: ActivatedRoute,
    private router: Router,
    private workflowService: WorkflowService,
    private cdr: ChangeDetectorRef,
  ) {}

  ngOnInit(): void {
    this.logId = Number(this.route.snapshot.paramMap.get('id') ?? 0);
    this.loadDetail();
  }

  goBack(): void {
    this.router.navigate(['/about-data-sources/nike-products/wf-exec-log']);
  }

  statusClass(status: string): string {
    switch (status) {
      case 'completed': return 'bg-emerald-100 text-emerald-700 border-emerald-200';
      case 'failed': return 'bg-red-100 text-red-700 border-red-200';
      case 'running': return 'bg-blue-100 text-blue-700 border-blue-200';
      default: return 'bg-slate-100 text-slate-600 border-slate-200';
    }
  }

  formatJson(obj: Record<string, any> | null): string {
    if (!obj) return '—';
    return JSON.stringify(obj, null, 2);
  }

  getEntries(obj: Record<string, any> | null): { key: string; value: string }[] {
    if (!obj) return [];
    return Object.entries(obj).map(([key, value]) => ({
      key,
      value: typeof value === 'object' ? JSON.stringify(value) : String(value),
    }));
  }

  private loadDetail(): void {
    this.loading = true;
    this.errorMessage = '';
    this.workflowService.getWfExecLogById(this.logId).subscribe({
      next: (data) => {
        this.detail = data;
        this.loading = false;
        this.cdr.detectChanges();
      },
      error: (err) => {
        this.errorMessage = err?.error?.detail || 'Failed to load execution log detail.';
        this.detail = null;
        this.loading = false;
        this.cdr.detectChanges();
      },
    });
  }
}
