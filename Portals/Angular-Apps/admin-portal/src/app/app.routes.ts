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
import { DataSources } from './pages/data-management/data-sources/data-sources';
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
  { path: 'data-management/data-sources', component: DataSources, canActivate: [authGuard] },
];
