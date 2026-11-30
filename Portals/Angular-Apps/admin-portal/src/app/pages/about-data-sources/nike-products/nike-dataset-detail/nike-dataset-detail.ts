import { Component, OnInit, ChangeDetectorRef } from '@angular/core';
import { ActivatedRoute, Router } from '@angular/router';
import { NgClass } from '@angular/common';
import { LucideAngularModule } from 'lucide-angular';
import {
  HardDrive,
  ArrowLeft,
  Tag,
  MapPin,
  Clock,
} from 'lucide-angular';
import { MasterDataService, AppEndPointDefRecord } from '../../../../services/masterdata';

@Component({
  selector: 'app-ds-nike-dataset-detail',
  standalone: true,
  imports: [LucideAngularModule, NgClass],
  templateUrl: './nike-dataset-detail.html',
  styleUrl: './nike-dataset-detail.scss',
})
export class NikeDatasetDetailComponent implements OnInit {
  readonly HardDrive = HardDrive;
  readonly ArrowLeft = ArrowLeft;
  readonly Tag = Tag;
  readonly MapPin = MapPin;
  readonly Clock = Clock;

  loading = false;
  errorMessage = '';
  record: AppEndPointDefRecord | null = null;

  constructor(
    private route: ActivatedRoute,
    private router: Router,
    private masterDataService: MasterDataService,
    private cdr: ChangeDetectorRef,
  ) {}

  ngOnInit(): void {
    const id = Number(this.route.snapshot.paramMap.get('id'));
    if (id) {
      this.loadDetail(id);
    }
  }

  goBack(): void {
    this.router.navigate(['/about-data-sources/nike-products/nike-datasets']);
  }

  typeClass(type: string): string {
    switch (type) {
      case 'local_file_system': return 'bg-emerald-100 text-emerald-700 border-emerald-200';
      case 'partner_api': return 'bg-blue-100 text-blue-700 border-blue-200';
      case 'aws_s3': return 'bg-amber-100 text-amber-700 border-amber-200';
      case 'azure_blob': return 'bg-indigo-100 text-indigo-700 border-indigo-200';
      case 'gcp_blob': return 'bg-red-100 text-red-700 border-red-200';
      default: return 'bg-slate-100 text-slate-600 border-slate-200';
    }
  }

  private loadDetail(id: number): void {
    this.loading = true;
    this.masterDataService.getAppEndPointDefById(id).subscribe({
      next: (resp) => {
        this.record = resp;
        this.loading = false;
        this.cdr.detectChanges();
      },
      error: (err) => {
        this.errorMessage = err?.error?.detail || 'Failed to load dataset detail.';
        this.loading = false;
        this.cdr.detectChanges();
      },
    });
  }
}
