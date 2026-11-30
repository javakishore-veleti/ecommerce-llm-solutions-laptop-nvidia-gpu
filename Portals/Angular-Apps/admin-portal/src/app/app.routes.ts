import { Routes } from '@angular/router';
import { Home } from './pages/home/home';
import { SignIn } from './pages/sign-in/sign-in';
import { SearchCustomer } from './pages/customers/search-customer/search-customer';
import { CustomerCategories } from './pages/customers/customer-categories/customer-categories';
import { SearchProducts } from './pages/catalog/search-products/search-products';
import { ProductCategories } from './pages/catalog/product-categories/product-categories';
import { WorkflowDefinitions } from './pages/data-management/workflow-definitions/workflow-definitions';
import { WorkflowExecutions } from './pages/data-management/workflow-executions/workflow-executions';
import { InitialDatasets } from './pages/data-management/initial-datasets/initial-datasets';
import { Introduction } from './pages/about-data-sources/introduction/introduction';
import { LlmFineTuning } from './pages/about-data-sources/llm-fine-tuning/llm-fine-tuning';
import { LlmInferenceComponent } from './pages/about-data-sources/llm-inference/llm-inference';
import { LlmFromScratch } from './pages/about-data-sources/llm-from-scratch/llm-from-scratch';
import { DownloadingDatasetsComponent } from './pages/about-data-sources/downloading-datasets/downloading-datasets';
import { CustomerAgentComponent } from './pages/about-data-sources/customer-agent/customer-agent';
import { ProductAgentComponent } from './pages/about-data-sources/product-agent/product-agent';
import { ReviewsAgentComponent } from './pages/about-data-sources/reviews-agent/reviews-agent';
import { FineTunedAgentsComponent } from './pages/about-data-sources/fine-tuned-agents/fine-tuned-agents';
import { IntelligentSearch } from './pages/about-data-sources/intelligent-search/intelligent-search';
import { DbTablesComponent } from './pages/data-management/db-tables/db-tables';
import { NikeProductsAboutComponent } from './pages/about-data-sources/nike-products/about/about';
import { NikeLlmInferencesComponent } from './pages/about-data-sources/nike-products/llm-inferences/llm-inferences';
import { NikeAirflowDagsComponent } from './pages/about-data-sources/nike-products/airflow-dags/airflow-dags';
import { NikeWfExecLogComponent } from './pages/about-data-sources/nike-products/wf-exec-log/wf-exec-log';
import { NikeWfExecLogDetailComponent } from './pages/about-data-sources/nike-products/wf-exec-log-detail/wf-exec-log-detail';
import { NikeDatasetsComponent } from './pages/about-data-sources/nike-products/nike-datasets/nike-datasets';
import { NikeDatasetDetailComponent } from './pages/about-data-sources/nike-products/nike-dataset-detail/nike-dataset-detail';
import { ApacheAirflowComponent } from './pages/administration/apache-airflow/apache-airflow';
import { AppEndpointsComponent } from './pages/administration/app-endpoints/app-endpoints';
import { AppEndpointDetailComponent } from './pages/administration/app-endpoint-detail/app-endpoint-detail';
import { SystemSettingsComponent } from './pages/administration/system-settings/system-settings';
import { SystemSettingsDetailComponent } from './pages/administration/system-settings-detail/system-settings-detail';
import { authGuard } from './guards/auth.guard';

export const routes: Routes = [
  { path: '', redirectTo: 'home', pathMatch: 'full' },
  { path: 'sign-in', component: SignIn },
  { path: 'home', component: Home, canActivate: [authGuard] },
  { path: 'customers/search', component: SearchCustomer, canActivate: [authGuard] },
  { path: 'customers/categories', component: CustomerCategories, canActivate: [authGuard] },
  { path: 'catalog/search', component: SearchProducts, canActivate: [authGuard] },
  { path: 'catalog/categories', component: ProductCategories, canActivate: [authGuard] },
  { path: 'data-management/workflow-definitions', component: WorkflowDefinitions, canActivate: [authGuard] },
  { path: 'data-management/workflow-executions', component: WorkflowExecutions, canActivate: [authGuard] },
  { path: 'data-management/initial-datasets', component: InitialDatasets, canActivate: [authGuard] },
  { path: 'data-management/db-tables', component: DbTablesComponent, canActivate: [authGuard] },
  { path: 'about-data-sources/introduction', component: Introduction, canActivate: [authGuard] },
  { path: 'about-data-sources/llm-fine-tuning', component: LlmFineTuning, canActivate: [authGuard] },
  { path: 'about-data-sources/llm-inference', component: LlmInferenceComponent, canActivate: [authGuard] },
  { path: 'about-data-sources/llm-from-scratch', component: LlmFromScratch, canActivate: [authGuard] },
  { path: 'about-data-sources/downloading-datasets', component: DownloadingDatasetsComponent, canActivate: [authGuard] },
  { path: 'about-data-sources/customer-agent', component: CustomerAgentComponent, canActivate: [authGuard] },
  { path: 'about-data-sources/product-agent', component: ProductAgentComponent, canActivate: [authGuard] },
  { path: 'about-data-sources/reviews-agent', component: ReviewsAgentComponent, canActivate: [authGuard] },
  { path: 'about-data-sources/fine-tuned-agents', component: FineTunedAgentsComponent, canActivate: [authGuard] },
  { path: 'about-data-sources/nike-products/about', component: NikeProductsAboutComponent, canActivate: [authGuard] },
  { path: 'about-data-sources/nike-products/llm-inferences', component: NikeLlmInferencesComponent, canActivate: [authGuard] },
  { path: 'about-data-sources/nike-products/airflow-dags', component: NikeAirflowDagsComponent, canActivate: [authGuard] },
  { path: 'about-data-sources/nike-products/wf-exec-log', component: NikeWfExecLogComponent, canActivate: [authGuard] },
  { path: 'about-data-sources/nike-products/wf-exec-log/:id', component: NikeWfExecLogDetailComponent, canActivate: [authGuard] },
  { path: 'about-data-sources/nike-products/nike-datasets', component: NikeDatasetsComponent, canActivate: [authGuard] },
  { path: 'about-data-sources/nike-products/nike-datasets/:id', component: NikeDatasetDetailComponent, canActivate: [authGuard] },
  { path: 'about-data-sources/intelligent-search', component: IntelligentSearch, canActivate: [authGuard] },
  { path: 'administration/apache-airflow', component: ApacheAirflowComponent, canActivate: [authGuard] },
  { path: 'administration/app-endpoints', component: AppEndpointsComponent, canActivate: [authGuard] },
  { path: 'administration/app-endpoints/:id', component: AppEndpointDetailComponent, canActivate: [authGuard] },
  { path: 'administration/system-settings', component: SystemSettingsComponent, canActivate: [authGuard] },
  { path: 'administration/system-settings/:id', component: SystemSettingsDetailComponent, canActivate: [authGuard] },
];
