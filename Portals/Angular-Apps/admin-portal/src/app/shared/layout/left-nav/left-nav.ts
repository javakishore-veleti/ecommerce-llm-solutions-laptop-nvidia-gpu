import { Component } from '@angular/core';
import { Router, RouterLink, RouterLinkActive } from '@angular/router';
import { LucideAngularModule, Home, Users, ShoppingBag, Database, Search, LayoutGrid, Workflow, Play, HardDrive, Download } from 'lucide-angular';

interface NavItem {
  label: string;
  route: string;
  icon: any;
}

interface NavGroup {
  title: string;
  items: NavItem[];
}

@Component({
  selector: 'app-left-nav',
  imports: [RouterLink, RouterLinkActive, LucideAngularModule],
  templateUrl: './left-nav.html',
  styleUrl: './left-nav.scss',
})
export class LeftNav {
  readonly HomeIcon = Home;
  readonly UsersIcon = Users;
  readonly ShoppingBagIcon = ShoppingBag;
  readonly DatabaseIcon = Database;
  readonly SearchIcon = Search;
  readonly LayoutGridIcon = LayoutGrid;
  readonly WorkflowIcon = Workflow;
  readonly PlayIcon = Play;
  readonly HardDriveIcon = HardDrive;
  readonly DownloadIcon = Download;

  navGroups: NavGroup[] = [
    {
      title: 'Main',
      items: [
        { label: 'Dashboard', route: '/home', icon: this.HomeIcon },
      ],
    },
    {
      title: 'Customers',
      items: [
        { label: 'Search Customers', route: '/customers/search', icon: this.SearchIcon },
        { label: 'Categories', route: '/customers/categories', icon: this.LayoutGridIcon },
      ],
    },
    {
      title: 'Catalog',
      items: [
        { label: 'Search Products', route: '/catalog/search', icon: this.SearchIcon },
        { label: 'Categories', route: '/catalog/categories', icon: this.LayoutGridIcon },
      ],
    },
    {
      title: 'Data Management',
      items: [
        { label: 'Workflows', route: '/data-management/workflow-definitions', icon: this.WorkflowIcon },
        { label: 'Executions', route: '/data-management/workflow-executions', icon: this.PlayIcon },
        { label: 'Datasets', route: '/data-management/initial-datasets', icon: this.HardDriveIcon },
        { label: 'Data Sources', route: '/data-management/data-sources', icon: this.DownloadIcon },
      ],
    },
  ];

  constructor(private router: Router) {}
}
