import { Component } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { CustomerService, CustomerRecord } from '../../../services/customer';

@Component({
  selector: 'app-search-customer',
  imports: [FormsModule],
  templateUrl: './search-customer.html',
  styleUrl: './search-customer.scss',
})
export class SearchCustomer {
  searchCriteriaOpen = true;
  resultsOpen = true;

  // Search criteria
  searchUsername = '';
  searchEmail = '';
  searchCustomerType = '';

  // Results
  customers: CustomerRecord[] = [];
  filteredCustomers: CustomerRecord[] = [];
  sortColumn = '';
  sortDirection: 'asc' | 'desc' = 'asc';

  // Column filters
  filterUsername = '';
  filterEmail = '';
  filterType = '';
  filterStatus = '';

  // Pagination
  pageSize = 10;
  currentPage = 1;

  customerTypes = ['Individual', 'Business', 'Fleet', 'Partner', 'CompanyEmployee', 'PartnerEmployee'];

  constructor(private customerService: CustomerService) {}

  search(): void {
    this.customerService.getAllCustomers().subscribe({
      next: (resp) => {
        this.customers = (resp.customers || []).slice(0, 100);
        this.applyFilters();
        this.currentPage = 1;
      },
      error: () => {
        this.customers = [];
        this.filteredCustomers = [];
      }
    });
  }

  clear(): void {
    this.searchUsername = '';
    this.searchEmail = '';
    this.searchCustomerType = '';
    this.customers = [];
    this.filteredCustomers = [];
  }

  applyFilters(): void {
    this.filteredCustomers = this.customers.filter(c =>
      (!this.filterUsername || c.username?.toLowerCase().includes(this.filterUsername.toLowerCase())) &&
      (!this.filterEmail || c.email?.toLowerCase().includes(this.filterEmail.toLowerCase())) &&
      (!this.filterType || c.customer_type?.toLowerCase().includes(this.filterType.toLowerCase())) &&
      (!this.filterStatus || c.status?.toLowerCase().includes(this.filterStatus.toLowerCase()))
    );
    this.currentPage = 1;
  }

  sort(column: string): void {
    if (this.sortColumn === column) {
      this.sortDirection = this.sortDirection === 'asc' ? 'desc' : 'asc';
    } else {
      this.sortColumn = column;
      this.sortDirection = 'asc';
    }
    this.filteredCustomers.sort((a: any, b: any) => {
      const valA = (a[column] || '').toString().toLowerCase();
      const valB = (b[column] || '').toString().toLowerCase();
      const cmp = valA.localeCompare(valB);
      return this.sortDirection === 'asc' ? cmp : -cmp;
    });
  }

  get pagedCustomers(): CustomerRecord[] {
    const start = (this.currentPage - 1) * this.pageSize;
    return this.filteredCustomers.slice(start, start + this.pageSize);
  }

  get totalPages(): number {
    return Math.ceil(this.filteredCustomers.length / this.pageSize);
  }

  goToPage(page: number): void {
    if (page >= 1 && page <= this.totalPages) {
      this.currentPage = page;
    }
  }
}
