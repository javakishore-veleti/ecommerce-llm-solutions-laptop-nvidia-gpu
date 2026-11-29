import { Component, OnInit, ChangeDetectorRef } from '@angular/core';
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

interface AirflowVarInfo {
  key: string;
  description: string;
  required: boolean;
  is_secret: boolean;
  planned_value: string | null;
  airflow_value: string | null;
  exists_in_airflow: boolean;
}

interface AirflowVarsResp {
  variables: AirflowVarInfo[];
  airflow_reachable: boolean;
  last_synced_at: string | null;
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

  allVars: AirflowVarInfo[] = [];

  get variables(): AirflowVarInfo[] {
    return this.allVars.filter(v => !v.is_secret);
  }

  get secrets(): AirflowVarInfo[] {
    return this.allVars.filter(v => v.is_secret);
  }

  private apiBase = environment.workflowsServiceUrl;

  constructor(private http: HttpClient, private cdr: ChangeDetectorRef) {}

  ngOnInit(): void {
    this.loadVariables();
  }

  toggleSyncSettings(): void {
    this.syncSettingsExpanded = !this.syncSettingsExpanded;
  }

  maskSecret(value: string | null | undefined): string {
    if (!value) return '—';
    if (value.length <= 3) return value[0] + '***';
    return value.substring(0, 3) + '***';
  }

  async loadVariables(): Promise<void> {
    this.checkingStatus = true;
    this.cdr.detectChanges();
    const url = `${this.apiBase}/airflow/variables`;
    console.log('[Airflow] loadVariables GET', url);
    try {
      const response = await fetch(url);
      const resp: AirflowVarsResp = await response.json();
      console.log('[Airflow] loadVariables OK — vars:', resp.variables?.length, 'reachable:', resp.airflow_reachable);
      this.airflowReachable = resp.airflow_reachable;
      this.allVars = resp.variables || [];
      this.lastSyncTime = resp.last_synced_at ? new Date(resp.last_synced_at).toLocaleString() : null;
      this.checkingStatus = false;
      this.cdr.detectChanges();
    } catch (err) {
      console.error('[Airflow] loadVariables ERROR', err);
      this.airflowReachable = null;
      this.checkingStatus = false;
      this.cdr.detectChanges();
    }
  }

  async syncNow(): Promise<void> {
    this.syncStatus = 'syncing';
    this.syncError = null;
    this.syncDetails = [];
    this.cdr.detectChanges();

    try {
      const response = await fetch(`${this.apiBase}/airflow/sync-variables`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: '{}',
      });
      const resp = await response.json();
      console.log('[Airflow] syncNow OK — synced:', resp.synced, 'failed:', resp.failed);
      this.syncDetails = resp.details;
      if (resp.failed === 0) {
        this.syncStatus = 'success';
      } else {
        this.syncStatus = 'error';
        this.syncError = `${resp.failed} variable(s) failed to sync`;
      }
      this.cdr.detectChanges();
      await this.loadVariables();
    } catch (err: any) {
      console.error('[Airflow] syncNow ERROR', err);
      this.syncStatus = 'error';
      this.syncError = err.message || 'Failed to reach Workflows Service';
      this.cdr.detectChanges();
    }
  }
}
