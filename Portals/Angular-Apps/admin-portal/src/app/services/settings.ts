import { Injectable } from '@angular/core';
import { HttpClient, HttpParams } from '@angular/common/http';
import { Observable } from 'rxjs';
import { environment } from '../../environments/environment';

export interface SettingsRecord {
  id: string;
  purpose: string;
  source: string;
  target: string;
  optional_fields: Record<string, string> | null;
  status: string;
  latest_status: string;
  latest_status_dt: string;
  first_status_dt: string;
  created_on: string;
  updated_on: string;
  created_by: string;
  updated_by: string;
  error_message?: string;
}

export interface SettingsListResponse {
  settings: SettingsRecord[];
  purposes: string[];
  error_message?: string;
}

@Injectable({ providedIn: 'root' })
export class SettingsService {
  private baseUrl = `${environment.masterDataServiceUrl}/settings`;

  constructor(private http: HttpClient) {}

  getRecentSettings(filters?: {
    purpose?: string;
    status?: string;
    created_on_from?: string;
    created_on_to?: string;
    updated_on_from?: string;
    updated_on_to?: string;
    latest_status_dt_from?: string;
    latest_status_dt_to?: string;
    limit?: number;
  }): Observable<SettingsListResponse> {
    let params = new HttpParams();
    if (filters) {
      Object.entries(filters).forEach(([key, value]) => {
        if (value !== undefined && value !== null && value !== '') {
          params = params.set(key, String(value));
        }
      });
    }
    return this.http.get<SettingsListResponse>(this.baseUrl, { params });
  }

  getSettingsById(id: string): Observable<SettingsRecord> {
    return this.http.get<SettingsRecord>(`${this.baseUrl}/${id}`);
  }

  createSettings(data: {
    purpose: string;
    source?: string;
    target?: string;
    optional_fields?: Record<string, string>;
    status?: string;
    created_by?: string;
  }): Observable<SettingsRecord> {
    return this.http.post<SettingsRecord>(this.baseUrl, data);
  }
}
