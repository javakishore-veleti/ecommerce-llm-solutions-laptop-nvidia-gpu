import { Component } from '@angular/core';
import { Router, RouterLink, RouterLinkActive } from '@angular/router';
import { LucideAngularModule, Home, Users, ShoppingBag, Database, Search, LayoutGrid, Workflow, Play, HardDrive, Download, BookOpen, Brain, Cpu, Server, Bot, Zap, Star, Layers, Settings } from 'lucide-angular';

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
  readonly BookOpenIcon = BookOpen;
  readonly BrainIcon = Brain;
  readonly CpuIcon = Cpu;
  readonly ServerIcon = Server;
  readonly BotIcon = Bot;
  readonly ZapIcon = Zap;
  readonly StarIcon = Star;
  readonly LayersIcon = Layers;
  readonly SettingsIcon = Settings;

  navGroups: NavGroup[] = [
    {
      title: 'Main',
      items: [
        { label: 'Dashboard', route: '/home', icon: this.HomeIcon },
      ],
    },
    {
      title: 'Nike Products',
      items: [
        { label: 'About', route: '/about-data-sources/nike-products/about', icon: this.ShoppingBagIcon },
        { label: 'Nike Datasets', route: '/about-data-sources/nike-products/nike-datasets', icon: this.HardDriveIcon },
        { label: 'LLM Inferences', route: '/about-data-sources/nike-products/llm-inferences', icon: this.CpuIcon },
        { label: 'Airflow DAGs', route: '/about-data-sources/nike-products/airflow-dags', icon: this.WorkflowIcon },
        { label: 'WF Exec Log', route: '/about-data-sources/nike-products/wf-exec-log', icon: this.PlayIcon },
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
        { label: 'DB Tables', route: '/data-management/db-tables', icon: this.DatabaseIcon },
      ],
    },
    {
      title: 'Administration',
      items: [
        { label: 'Apache Airflow', route: '/administration/apache-airflow', icon: this.WorkflowIcon },
        { label: 'App Endpoints', route: '/administration/app-endpoints', icon: this.ServerIcon },
        { label: 'System Settings', route: '/administration/system-settings', icon: this.SettingsIcon },
      ],
    },
    {
      title: 'About Data Sources',
      items: [
        { label: 'Introduction', route: '/about-data-sources/introduction', icon: this.BookOpenIcon },
        { label: 'LLM Fine-Tuning', route: '/about-data-sources/llm-fine-tuning', icon: this.BrainIcon },
        { label: 'LLM Inference', route: '/about-data-sources/llm-inference', icon: this.CpuIcon },
        { label: 'LLM From Scratch', route: '/about-data-sources/llm-from-scratch', icon: this.ZapIcon },
        { label: 'Downloading Datasets', route: '/about-data-sources/downloading-datasets', icon: this.DownloadIcon },
        { label: 'Customer Agent', route: '/about-data-sources/customer-agent', icon: this.BotIcon },
        { label: 'Product Agent', route: '/about-data-sources/product-agent', icon: this.ShoppingBagIcon },
        { label: 'Reviews Agent', route: '/about-data-sources/reviews-agent', icon: this.StarIcon },
        { label: 'Fine-Tuned Agents', route: '/about-data-sources/fine-tuned-agents', icon: this.LayersIcon },
        { label: 'Intelligent Search', route: '/about-data-sources/intelligent-search', icon: this.SearchIcon },
      ],
    },
  ];

  constructor(private router: Router) {}
}
