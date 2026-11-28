import { Component } from '@angular/core';
import { LucideAngularModule, Database, Upload, FileSpreadsheet, CheckCircle } from 'lucide-angular';

@Component({
  selector: 'app-initial-datasets',
  imports: [LucideAngularModule],
  templateUrl: './initial-datasets.html',
  styleUrl: './initial-datasets.scss',
})
export class InitialDatasets {
  readonly DatabaseIcon = Database;
  readonly UploadIcon = Upload;
  readonly FileSpreadsheetIcon = FileSpreadsheet;
  readonly CheckCircleIcon = CheckCircle;

  datasets = [
    { name: 'Products', table: 'product', records: 6, lastSeeded: '2026-11-28', status: 'Loaded', icon: 'indigo' },
    { name: 'Customers', table: 'customer', records: 12, lastSeeded: '2026-11-28', status: 'Loaded', icon: 'purple' },
    { name: 'Subscriptions', table: 'subscription', records: 24, lastSeeded: '2026-11-28', status: 'Loaded', icon: 'blue' },
    { name: 'Country Mappings', table: 'country_product_map', records: 18, lastSeeded: '2026-11-28', status: 'Loaded', icon: 'emerald' },
    { name: 'App Users', table: 'app_user', records: 2, lastSeeded: '2026-11-28', status: 'Loaded', icon: 'amber' },
  ];
}
