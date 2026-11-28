import { Component } from '@angular/core';
import { LucideAngularModule, Workflow, Clock, Calendar, CheckCircle, AlertTriangle, Pause } from 'lucide-angular';

@Component({
  selector: 'app-workflow-definitions',
  imports: [LucideAngularModule],
  templateUrl: './workflow-definitions.html',
  styleUrl: './workflow-definitions.scss',
})
export class WorkflowDefinitions {
  readonly WorkflowIcon = Workflow;
  readonly ClockIcon = Clock;
  readonly CalendarIcon = Calendar;
  readonly CheckCircleIcon = CheckCircle;
  readonly AlertTriangleIcon = AlertTriangle;
  readonly PauseIcon = Pause;

  workflows = [
    { name: 'Customer Data Ingestion', dag_id: 'customer_data_ingest', schedule: 'Daily 2:00 AM', status: 'Active', lastRun: '2026-11-28 02:00', nextRun: '2026-11-29 02:00' },
    { name: 'Product Catalog Sync', dag_id: 'product_catalog_sync', schedule: 'Every 6 hours', status: 'Active', lastRun: '2026-11-28 12:00', nextRun: '2026-11-28 18:00' },
    { name: 'LLM Fine-Tuning Pipeline', dag_id: 'llm_fine_tuning', schedule: 'Weekly Sun 00:00', status: 'Active', lastRun: '2026-11-24 00:00', nextRun: '2026-12-01 00:00' },
    { name: 'Order Analytics ETL', dag_id: 'order_analytics_etl', schedule: 'Daily 4:00 AM', status: 'Paused', lastRun: '2026-11-27 04:00', nextRun: '-' },
    { name: 'Model Performance Monitor', dag_id: 'model_perf_monitor', schedule: 'Every 30 min', status: 'Active', lastRun: '2026-11-28 14:30', nextRun: '2026-11-28 15:00' },
  ];
}
