import { Component } from '@angular/core';
import { LucideAngularModule, Play, CheckCircle, XCircle, Clock, Timer } from 'lucide-angular';

@Component({
  selector: 'app-workflow-executions',
  imports: [LucideAngularModule],
  templateUrl: './workflow-executions.html',
  styleUrl: './workflow-executions.scss',
})
export class WorkflowExecutions {
  readonly PlayIcon = Play;
  readonly CheckCircleIcon = CheckCircle;
  readonly XCircleIcon = XCircle;
  readonly ClockIcon = Clock;
  readonly TimerIcon = Timer;

  executions = [
    { dag_id: 'customer_data_ingest', run_id: 'run_20261128_0200', status: 'Success', started: '2026-11-28 02:00:12', duration: '4m 32s' },
    { dag_id: 'product_catalog_sync', run_id: 'run_20261128_1200', status: 'Success', started: '2026-11-28 12:00:05', duration: '2m 18s' },
    { dag_id: 'model_perf_monitor', run_id: 'run_20261128_1430', status: 'Running', started: '2026-11-28 14:30:00', duration: '-' },
    { dag_id: 'llm_fine_tuning', run_id: 'run_20261124_0000', status: 'Success', started: '2026-11-24 00:00:08', duration: '2h 14m' },
    { dag_id: 'order_analytics_etl', run_id: 'run_20261127_0400', status: 'Failed', started: '2026-11-27 04:00:03', duration: '1m 05s' },
    { dag_id: 'product_catalog_sync', run_id: 'run_20261128_0600', status: 'Success', started: '2026-11-28 06:00:02', duration: '2m 22s' },
  ];

  getStatusClass(status: string): string {
    switch (status) {
      case 'Success': return 'text-xs font-medium bg-emerald-50 text-emerald-700 px-2.5 py-1 rounded-full';
      case 'Failed': return 'text-xs font-medium bg-red-50 text-red-700 px-2.5 py-1 rounded-full';
      case 'Running': return 'text-xs font-medium bg-blue-50 text-blue-700 px-2.5 py-1 rounded-full';
      default: return 'text-xs font-medium bg-slate-50 text-slate-700 px-2.5 py-1 rounded-full';
    }
  }
}
