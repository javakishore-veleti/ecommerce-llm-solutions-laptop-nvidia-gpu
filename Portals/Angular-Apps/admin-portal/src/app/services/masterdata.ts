import { Injectable } from '@angular/core';
import { HttpClient, HttpParams } from '@angular/common/http';
import { Observable } from 'rxjs';
import { environment } from '../../environments/environment';

export interface AppEndPointDefRecord {
  id: number;
  name: string;
  description: string;
  end_point_type: string;
  source_location: string;
  destination_location: string;
  category: string;
  sub_category: string;
  primary_tag: string;
  secondary_tag: string;
  third_tag: string;
  other_tags_json_list: string[] | null;
  created_at: string;
  updated_at: string;
  error_message?: string;
}

export interface AppEndPointDefListResponse {
  endpoints: AppEndPointDefRecord[];
  error_message?: string;
}

@Injectable({ providedIn: 'root' })
export class MasterDataService {
  private baseUrl = environment.masterDataServiceUrl;

  constructor(private http: HttpClient) {}

  getRecentAppEndPointDefs(filters?: {
    name?: string;
    category?: string;
    end_point_type?: string;
    created_at_from?: string;
    created_at_to?: string;
    updated_at_from?: string;
    updated_at_to?: string;
    limit?: number;
  }): Observable<AppEndPointDefListResponse> {
    let params = new HttpParams();
    if (filters) {
      Object.entries(filters).forEach(([key, value]) => {
        if (value !== undefined && value !== null && value !== '') {
          params = params.set(key, String(value));
        }
      });
    }
    return this.http.get<AppEndPointDefListResponse>(`${this.baseUrl}/app-end-point-defs`, { params });
  }

  getAppEndPointDefById(id: number): Observable<AppEndPointDefRecord> {
    return this.http.get<AppEndPointDefRecord>(`${this.baseUrl}/app-end-point-defs/${id}`);
  }
}
