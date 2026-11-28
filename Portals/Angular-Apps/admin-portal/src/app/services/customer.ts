import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { environment } from '../../environments/environment';

export interface CustomerRecord {
  customer_id: number;
  username: string;
  first_name: string;
  last_name: string;
  email: string;
  customer_type: string;
  status: string;
  created_at: string;
}

export interface CustomerListResponse {
  customers: CustomerRecord[];
}

@Injectable({ providedIn: 'root' })
export class CustomerService {
  private baseUrl = `${environment.customerServiceUrl}/customers`;

  constructor(private http: HttpClient) {}

  getAllCustomers(): Observable<CustomerListResponse> {
    return this.http.get<CustomerListResponse>(this.baseUrl);
  }

  getCustomerById(id: number): Observable<CustomerRecord> {
    return this.http.get<CustomerRecord>(`${this.baseUrl}/${id}`);
  }
}
