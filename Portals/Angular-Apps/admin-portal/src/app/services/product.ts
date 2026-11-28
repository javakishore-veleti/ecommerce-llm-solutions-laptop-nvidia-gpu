import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { environment } from '../../environments/environment';

export interface ProductRecord {
  product_id: number;
  product_name: string;
  product_code: string;
  product_level: string;
  status: string;
  effective_start_datetime: string;
  effective_end_datetime: string;
  bundle_items: any[];
}

export interface ProductListResponse {
  products: ProductRecord[];
}

@Injectable({ providedIn: 'root' })
export class ProductService {
  private baseUrl = `${environment.masterDataServiceUrl}/products`;

  constructor(private http: HttpClient) {}

  getAllProducts(): Observable<ProductListResponse> {
    return this.http.get<ProductListResponse>(this.baseUrl);
  }

  getBundledProducts(): Observable<ProductListResponse> {
    return this.http.get<ProductListResponse>(`${this.baseUrl}/bundled`);
  }

  getProductByCode(code: string): Observable<ProductRecord> {
    return this.http.get<ProductRecord>(`${this.baseUrl}/${code}`);
  }

  getProductsByCountry(countryCode: string): Observable<ProductListResponse> {
    return this.http.get<ProductListResponse>(`${this.baseUrl}/country/${countryCode}`);
  }
}
