import { Component, OnInit, ChangeDetectorRef } from '@angular/core';
import { Router, RouterLink } from '@angular/router';
import { NgClass, DecimalPipe } from '@angular/common';
import { LucideAngularModule } from 'lucide-angular';
import {
  HardDrive,
  Download,
  Database,
  Server,
  Layers,
  RefreshCw,
  ArrowRight,
  ExternalLink,
} from 'lucide-angular';
import { MasterDataService, DatasetRecord } from '../../../../services/masterdata';

interface PhaseInfo {
  label: string;
  status: string;
  endpointName: string | null;
  endpointLocation: string | null;
  icon: any;
  colorClass: string;
  statusLabel: string;
  isNever: boolean;
}

@Component({
  selector: 'app-ds-nike-datasets',
  standalone: true,
  imports: [LucideAngularModule, NgClass, DecimalPipe, RouterLink],
  templateUrl: './nike-datasets.html',
  styleUrl: './nike-datasets.scss',
})
export class NikeDatasetsComponent implements OnInit {
  readonly HardDrive = HardDrive;
  readonly Download = Download;
  readonly Database = Database;
  readonly Server = Server;
  readonly Layers = Layers;
  readonly RefreshCw = RefreshCw;
  readonly ArrowRight = ArrowRight;
  readonly ExternalLink = ExternalLink;

  loading = false;
  errorMessage = '';
  allRows: DatasetRecord[] = [];

  constructor(
    private masterDataService: MasterDataService,
    private cdr: ChangeDetectorRef,
    private router: Router,
  ) {}

  ngOnInit(): void {
    this.fetchData();
  }

  getPhases(ds: DatasetRecord): PhaseInfo[] {
    return [
      {
        label: 'Raw Data Import',
        status: ds.raw_data_import_status,
        endpointName: ds.raw_data_import_endpoint_name,
        endpointLocation: ds.raw_data_import_endpoint_location,
        icon: this.Download,
        isNever: this.isNeverStatus(ds.raw_data_import_status),
        ...this.phaseStyle(ds.raw_data_import_status),
      },
      {
        label: 'Raw Data Persist',
        status: ds.raw_data_persist_status,
        endpointName: ds.raw_data_persist_endpoint_name,
        endpointLocation: ds.raw_data_persist_endpoint_location,
        icon: this.Database,
        isNever: this.isNeverStatus(ds.raw_data_persist_status),
        ...this.phaseStyle(ds.raw_data_persist_status),
      },
      {
        label: 'Vector DB Index',
        status: ds.vector_db_index_status,
        endpointName: ds.vector_db_endpoint_name,
        endpointLocation: ds.vector_db_endpoint_location,
        icon: this.Server,
        isNever: this.isNeverStatus(ds.vector_db_index_status),
        ...this.phaseStyle(ds.vector_db_index_status),
      },
      {
        label: 'Datalake',
        status: ds.datalake_status,
        endpointName: ds.datalake_endpoint_name,
        endpointLocation: ds.datalake_endpoint_location,
        icon: this.Layers,
        isNever: this.isNeverStatus(ds.datalake_status),
        ...this.phaseStyle(ds.datalake_status),
      },
    ];
  }

  isNeverStatus(status: string): boolean {
    return status.includes('never');
  }

  phaseStyle(status: string): { colorClass: string; statusLabel: string } {
    switch (status) {
      case 'completed':
        return { colorClass: 'bg-emerald-100 text-emerald-700 border-emerald-200', statusLabel: 'Completed' };
      case 'in_progress':
        return { colorClass: 'bg-blue-100 text-blue-700 border-blue-200', statusLabel: 'In Progress' };
      case 'failed':
        return { colorClass: 'bg-red-100 text-red-700 border-red-200', statusLabel: 'Failed' };
      default:
        return { colorClass: 'bg-slate-100 text-slate-500 border-slate-200', statusLabel: this.formatStatus(status) };
    }
  }

  formatStatus(status: string): string {
    return status.replace(/_/g, ' ').replace(/\b\w/g, c => c.toUpperCase());
  }

  goToPipeline(datasetName: string): void {
    this.router.navigate(['/about-data-sources/nike-products/airflow-dags'], { queryParams: { dataset: datasetName } });
  }

  private fetchData(): void {
    this.loading = true;
    this.errorMessage = '';
    this.masterDataService.getDatasets('Nike Products').subscribe({
      next: (resp) => {
        this.allRows = resp.datasets || [];
        this.loading = false;
        this.cdr.detectChanges();
      },
      error: (err) => {
        this.errorMessage = err?.error?.detail || 'Failed to load Nike datasets. Is the MasterData Service running?';
        this.allRows = [];
        this.loading = false;
        this.cdr.detectChanges();
      },
    });
  }
}
