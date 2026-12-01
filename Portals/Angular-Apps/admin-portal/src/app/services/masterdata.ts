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

export interface PipelineStep {
  seq: number;
  name: string;
  workflow_id: string | null;
  description: string | null;
  type: string | null;
}

export interface DatasetRecord {
  id: number;
  name: string;
  display_name: string;
  description: string | null;
  category: string;
  sub_category: string | null;
  status: string;
  source_endpoint_id: number | null;
  destination_endpoint_id: number | null;
  storage_endpoint_id: number | null;
  db_schema: string | null;
  db_table: string | null;
  total_rows: number;
  pipeline_steps: PipelineStep[];
  config_json: Record<string, any> | null;
  source_endpoint_name: string | null;
  source_location: string | null;
  destination_endpoint_name: string | null;
  destination_location: string | null;
  storage_endpoint_name: string | null;
  storage_location: string | null;
  created_at: string | null;
  updated_at: string | null;
  error_message?: string;
}

export interface DatasetListResponse {
  datasets: DatasetRecord[];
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

  getDatasets(category?: string): Observable<DatasetListResponse> {
    let params = new HttpParams();
    if (category) {
      params = params.set('category', category);
    }
    return this.http.get<DatasetListResponse>(`${this.baseUrl}/datasets`, { params });
  }

  getDatasetByName(name: string): Observable<DatasetRecord> {
    return this.http.get<DatasetRecord>(`${this.baseUrl}/datasets/${name}`);
  }
}
