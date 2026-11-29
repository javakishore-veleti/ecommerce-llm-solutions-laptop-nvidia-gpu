import { Component, OnInit } from '@angular/core';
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

  constructor(private http: HttpClient) {}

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

  loadVariables(): void {
    this.checkingStatus = true;
    this.http.get<AirflowVarsResp>(`${this.apiBase}/airflow/variables`).subscribe({
      next: (resp) => {
        this.airflowReachable = resp.airflow_reachable;
        this.allVars = resp.variables;
        this.checkingStatus = false;
      },
      error: () => {
        this.airflowReachable = null;
        this.checkingStatus = false;
      },
    });
  }

  syncNow(): void {
    this.syncStatus = 'syncing';
    this.syncError = null;
    this.syncDetails = [];

    this.http.post<{
      synced: number;
      failed: number;
      details: { key: string; status: string; error?: string }[];
    }>(`${this.apiBase}/airflow/sync-variables`, {}).subscribe({
      next: (resp) => {
        this.syncDetails = resp.details;
        if (resp.failed === 0) {
          this.syncStatus = 'success';
        } else {
          this.syncStatus = 'error';
          this.syncError = `${resp.failed} variable(s) failed to sync`;
        }
        this.lastSyncTime = new Date().toLocaleString();
        this.loadVariables();
      },
      error: (err) => {
        this.syncStatus = 'error';
        this.syncError = err.message || 'Failed to reach Workflows Service';
      },
    });
  }
}
