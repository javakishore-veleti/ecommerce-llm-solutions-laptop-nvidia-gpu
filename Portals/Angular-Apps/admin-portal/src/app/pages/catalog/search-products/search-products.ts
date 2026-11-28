import { Component } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { ProductService, ProductRecord } from '../../../services/product';

@Component({
  selector: 'app-search-products',
  imports: [FormsModule],
  templateUrl: './search-products.html',
  styleUrl: './search-products.scss',
})
export class SearchProducts {
  searchCriteriaOpen = true;
  resultsOpen = true;

  searchProductCode = '';
  searchProductLevel = '';
  searchCountry = '';

  products: ProductRecord[] = [];
  filteredProducts: ProductRecord[] = [];
  sortColumn = '';
  sortDirection: 'asc' | 'desc' = 'asc';

  filterName = '';
  filterCode = '';
  filterLevel = '';
  filterStatus = '';

  pageSize = 10;
  currentPage = 1;

  constructor(private productService: ProductService) {}

  search(): void {
    this.productService.getAllProducts().subscribe({
      next: (resp) => {
        this.products = (resp.products || []).slice(0, 100);
        this.applyFilters();
        this.currentPage = 1;
      },
      error: () => {
        this.products = [];
        this.filteredProducts = [];
      }
    });
  }

  clear(): void {
    this.searchProductCode = '';
    this.searchProductLevel = '';
    this.searchCountry = '';
    this.products = [];
    this.filteredProducts = [];
  }

  applyFilters(): void {
    this.filteredProducts = this.products.filter(p =>
      (!this.filterName || p.product_name?.toLowerCase().includes(this.filterName.toLowerCase())) &&
      (!this.filterCode || p.product_code?.toLowerCase().includes(this.filterCode.toLowerCase())) &&
      (!this.filterLevel || p.product_level?.toLowerCase().includes(this.filterLevel.toLowerCase())) &&
      (!this.filterStatus || p.status?.toLowerCase().includes(this.filterStatus.toLowerCase()))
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
    this.filteredProducts.sort((a: any, b: any) => {
      const valA = (a[column] || '').toString().toLowerCase();
      const valB = (b[column] || '').toString().toLowerCase();
      const cmp = valA.localeCompare(valB);
      return this.sortDirection === 'asc' ? cmp : -cmp;
    });
  }

  get pagedProducts(): ProductRecord[] {
    const start = (this.currentPage - 1) * this.pageSize;
    return this.filteredProducts.slice(start, start + this.pageSize);
  }

  get totalPages(): number {
    return Math.ceil(this.filteredProducts.length / this.pageSize);
  }

  goToPage(page: number): void {
    if (page >= 1 && page <= this.totalPages) {
      this.currentPage = page;
    }
  }
}
