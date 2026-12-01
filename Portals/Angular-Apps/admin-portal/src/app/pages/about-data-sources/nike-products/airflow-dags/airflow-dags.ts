import { Component, OnInit, ChangeDetectorRef } from '@angular/core';
import { NgClass, DecimalPipe } from '@angular/common';
import { LucideAngularModule } from 'lucide-angular';
import {
  Workflow,
  ArrowRight,
  Download,
  Database,
  Server,
  Layers,
  Play,
  Loader2,
  CheckCircle2,
  XCircle,
} from 'lucide-angular';
import { MasterDataService, DatasetRecord, PipelineStep } from '../../../../services/masterdata';
import { WorkflowService } from '../../../../services/workflow';

const STEP_COLORS: string[] = ['amber', 'blue', 'teal', 'emerald', 'purple', 'indigo', 'cyan'];

@Component({
  selector: 'app-ds-nike-airflow-dags',
  standalone: true,
  imports: [LucideAngularModule, NgClass, DecimalPipe],
  templateUrl: './airflow-dags.html',
  styleUrl: './airflow-dags.scss',
})
export class NikeAirflowDagsComponent implements OnInit {
  readonly Workflow = Workflow;
  readonly ArrowRight = ArrowRight;
  readonly Download = Download;
  readonly Database = Database;
  readonly Server = Server;
  readonly Layers = Layers;
  readonly Play = Play;
  readonly Loader2 = Loader2;
  readonly CheckCircle2 = CheckCircle2;
  readonly XCircle = XCircle;

  dataset: DatasetRecord | null = null;
  loading = false;
  errorMessage = '';

  triggerState: Record<string, { loading: boolean; message: string; success: boolean | null }> = {};

  constructor(
    private masterDataService: MasterDataService,
    private workflowService: WorkflowService,
    private cdr: ChangeDetectorRef,
  ) {}

  ngOnInit(): void {
    this.fetchDataset();
  }

  fetchDataset(): void {
    this.loading = true;
    this.errorMessage = '';
    this.masterDataService.getDatasetByName('nike_products_66k').subscribe({
      next: (record) => {
        this.dataset = record;
        this.loading = false;
        this.loadLatestRunStates(record);
        this.cdr.detectChanges();
      },
      error: (err) => {
        this.errorMessage = err?.error?.detail || 'Failed to load dataset. Is MasterData Service running?';
        this.dataset = null;
        this.loading = false;
        this.cdr.detectChanges();
      },
    });
  }

  stepColor(index: number): string {
    return STEP_COLORS[index % STEP_COLORS.length];
  }

  stepIcon(step: PipelineStep) {
    const name = (step.name || '').toLowerCase();
    if (name.includes('download')) return this.Download;
    if (name.includes('ingest') || name.includes('postgres')) return this.Database;
    if (name.includes('collection') || name.includes('chromadb')) return this.Server;
    return this.Layers;
  }

  triggerWorkflow(workflowId: string, step: PipelineStep): void {
    this.triggerState[workflowId] = { loading: true, message: 'Triggering...', success: null };
    const conf: Record<string, any> = {
      dataset_name: this.dataset?.name,
      datazone_type: this.stepToDatazoneType(step),
    };
    if (step.endpoint_id) {
      conf['endpoint_id'] = step.endpoint_id;
    }
    this.workflowService.triggerDag(workflowId, conf).subscribe({
      next: (resp) => {
        this.triggerState[workflowId] = {
          loading: false,
          message: `Triggered — run: ${resp.dag_run_id}, state: ${resp.state}`,
          success: true,
        };
        this.cdr.detectChanges();
      },
      error: (err) => {
        const detail = err.error?.detail || err.message || 'Failed to trigger workflow';
        this.triggerState[workflowId] = { loading: false, message: detail, success: false };
        this.cdr.detectChanges();
      },
    });
  }

  loadLatestRunStates(dataset: DatasetRecord): void {
    for (const step of dataset.pipeline_steps) {
      if (!step.workflow_id) continue;
      this.workflowService.listDagRuns(step.workflow_id).subscribe({
        next: (resp) => {
          const runs = resp.workflows || [];
          if (runs.length > 0) {
            const latest = runs[0];
            const state = latest.state || 'unknown';
            const isRunning = state === 'running' || state === 'queued';
            const isSuccess = state === 'success';
            const isFailed = state === 'failed';
            this.triggerState[step.workflow_id!] = {
              loading: isRunning,
              message: isRunning ? `Running — ${latest.dag_run_id}` :
                       isSuccess ? `Completed — ${latest.dag_run_id}` :
                       isFailed ? `Failed — ${latest.dag_run_id}` :
                       `Last run: ${state} — ${latest.dag_run_id}`,
              success: isSuccess ? true : isFailed ? false : null,
            };
            this.cdr.detectChanges();
          }
        },
        error: () => {},
      });
    }
  }

  stepToDatazoneType(step: PipelineStep): string {
    const t = (step.type || '').toLowerCase();
    if (t === 'download' || t === 'import') return 'raw_data_import';
    if (t === 'ingest' || t === 'persist') return 'raw_data_persist';
    if (t === 'vector_store' || t === 'embeddings') return 'vector_db_index';
    if (t === 'datalake' || t === 'export') return 'datalake';
    return t;
  }
}
