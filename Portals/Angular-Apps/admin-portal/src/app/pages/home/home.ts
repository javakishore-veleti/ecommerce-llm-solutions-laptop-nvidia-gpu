import { Component, OnInit, ChangeDetectorRef } from '@angular/core';
import { RouterLink } from '@angular/router';
import { LucideAngularModule, Users, ShoppingBag, CreditCard, Globe, TrendingUp, ArrowUpRight, ArrowRight, Activity, Package, UserPlus, AlertTriangle } from 'lucide-angular';
import { WorkflowService } from '../../services/workflow';

@Component({
  selector: 'app-home',
  imports: [RouterLink, LucideAngularModule],
  templateUrl: './home.html',
  styleUrl: './home.scss',
})
export class Home implements OnInit {
  readonly UsersIcon = Users;
  readonly ShoppingBagIcon = ShoppingBag;
  readonly CreditCardIcon = CreditCard;
  readonly GlobeIcon = Globe;
  readonly TrendingUpIcon = TrendingUp;
  readonly ArrowUpRightIcon = ArrowUpRight;
  readonly ArrowRightIcon = ArrowRight;
  readonly ActivityIcon = Activity;
  readonly PackageIcon = Package;
  readonly UserPlusIcon = UserPlus;
  readonly AlertTriangleIcon = AlertTriangle;

  airflowSyncNeverRun = false;

  constructor(
    private workflowService: WorkflowService,
    private cdr: ChangeDetectorRef,
  ) {}

  ngOnInit(): void {
    this.workflowService.getAirflowSyncStatus().subscribe({
      next: (resp) => {
        this.airflowSyncNeverRun = resp.last_synced_at === null;
        this.cdr.detectChanges();
      },
      error: () => {
        this.airflowSyncNeverRun = true;
        this.cdr.detectChanges();
      },
    });
  }
}
