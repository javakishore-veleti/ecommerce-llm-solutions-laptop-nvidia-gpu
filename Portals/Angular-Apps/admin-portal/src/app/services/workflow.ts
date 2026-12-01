import { Injectable } from '@angular/core';
import { HttpClient, HttpParams } from '@angular/common/http';
import { Observable } from 'rxjs';
import { environment } from '../../environments/environment';

export interface WfExecLogRecord {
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
  input_data_json: Record<string, any> | null;
  runtime_data_json: Record<string, any> | null;
  comments_json: Record<string, any> | null;
  error_message?: string;
}

export interface WfExecLogListResponse {
  logs: WfExecLogRecord[];
  error_message?: string;
}

export interface WorkflowTriggerResponse {
  dag_id: string;
  dag_run_id: string;
  state: string;
  execution_date: string;
  error_message?: string;
}

@Injectable({ providedIn: 'root' })
export class WorkflowService {
  private baseUrl = environment.workflowsServiceUrl;

  constructor(private http: HttpClient) {}

  getRecentWfExecLogs(filters?: {
    dataset_category?: string;
    dataset_sub_category?: string;
    status?: string;
    wf_engine?: string;
    wf_id?: string;
    started_at_from?: string;
    started_at_to?: string;
    limit?: number;
  }): Observable<WfExecLogListResponse> {
    let params = new HttpParams();
    if (filters) {
      Object.entries(filters).forEach(([key, value]) => {
        if (value !== undefined && value !== null && value !== '') {
          params = params.set(key, String(value));
        }
      });
    }
    return this.http.get<WfExecLogListResponse>(`${this.baseUrl}/wf-exec-log`, { params });
  }

  getWfExecLogById(id: number): Observable<WfExecLogRecord> {
    return this.http.get<WfExecLogRecord>(`${this.baseUrl}/wf-exec-log/${id}`);
  }

  triggerDag(dagId: string, conf?: Record<string, any>): Observable<WorkflowTriggerResponse> {
    return this.http.post<WorkflowTriggerResponse>(`${this.baseUrl}/workflows/trigger`, {
      dag_id: dagId,
      conf,
    });
  }

  getDagStatus(dagId: string, dagRunId: string): Observable<WorkflowTriggerResponse> {
    return this.http.get<WorkflowTriggerResponse>(`${this.baseUrl}/workflows/status/${dagId}/${dagRunId}`);
  }

  listDagRuns(dagId: string): Observable<{ workflows: WorkflowTriggerResponse[] }> {
    return this.http.get<{ workflows: WorkflowTriggerResponse[] }>(`${this.baseUrl}/workflows/list/${dagId}`);
  }

  getAirflowSyncStatus(): Observable<{ last_synced_at: string | null }> {
    return this.http.get<{ last_synced_at: string | null }>(`${this.baseUrl}/airflow/sync-status`);
  }
}
