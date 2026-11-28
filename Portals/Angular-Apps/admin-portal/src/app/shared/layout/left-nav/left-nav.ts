import { Component } from '@angular/core';
import { Router, RouterLink, RouterLinkActive } from '@angular/router';

interface NavItem {
  label: string;
  route: string;
}

interface NavSection {
  prefix: string;
  items: NavItem[];
}

@Component({
  selector: 'app-left-nav',
  imports: [RouterLink, RouterLinkActive],
  templateUrl: './left-nav.html',
  styleUrl: './left-nav.scss',
})
export class LeftNav {
  sections: Record<string, NavItem[]> = {
    customers: [
      { label: 'Search Customer', route: '/customers/search' },
      { label: 'Customer Categories', route: '/customers/categories' },
    ],
    catalog: [
      { label: 'Search Products', route: '/catalog/search' },
      { label: 'Product Categories', route: '/catalog/categories' },
    ],
    'data-management': [
      { label: 'Workflow Definitions', route: '/data-management/workflow-definitions' },
      { label: 'Workflow Executions', route: '/data-management/workflow-executions' },
      { label: 'Initial Datasets', route: '/data-management/initial-datasets' },
    ],
  };

  currentItems: NavItem[] = [];

  constructor(private router: Router) {
    this.router.events.subscribe(() => {
      this.updateNav();
    });
  }

  private updateNav(): void {
    const url = this.router.url;
    if (url.startsWith('/customers')) {
      this.currentItems = this.sections['customers'];
    } else if (url.startsWith('/catalog')) {
      this.currentItems = this.sections['catalog'];
    } else if (url.startsWith('/data-management')) {
      this.currentItems = this.sections['data-management'];
    } else {
      this.currentItems = [];
    }
  }
}
