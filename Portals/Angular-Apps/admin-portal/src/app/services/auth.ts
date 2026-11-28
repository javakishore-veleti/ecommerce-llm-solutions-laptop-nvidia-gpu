import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable, BehaviorSubject, tap } from 'rxjs';
import { environment } from '../../environments/environment';

export interface LoginRequest {
  username: string;
  password: string;
}

export interface LoginResponse {
  access_token: string | null;
  token_type: string;
  error_message: string | null;
}

export interface AppUser {
  user_id: number;
  email: string;
  username: string;
  first_name: string;
  last_name: string;
  user_type: string;
  main_role: string;
}

@Injectable({ providedIn: 'root' })
export class AuthService {
  private baseUrl = environment.authServiceUrl;
  private loggedIn = new BehaviorSubject<boolean>(this.hasToken());

  isLoggedIn$ = this.loggedIn.asObservable();

  constructor(private http: HttpClient) {}

  login(req: LoginRequest): Observable<LoginResponse> {
    return this.http.post<LoginResponse>(`${this.baseUrl}/auth/login`, req).pipe(
      tap((resp) => {
        if (resp.access_token) {
          localStorage.setItem('access_token', resp.access_token);
          localStorage.setItem('username', req.username);
          this.loggedIn.next(true);
        }
      })
    );
  }

  logout(): void {
    localStorage.removeItem('access_token');
    localStorage.removeItem('username');
    this.loggedIn.next(false);
  }

  getToken(): string | null {
    return localStorage.getItem('access_token');
  }

  getUsername(): string | null {
    return localStorage.getItem('username');
  }

  isLoggedIn(): boolean {
    return this.hasToken();
  }

  private hasToken(): boolean {
    return !!localStorage.getItem('access_token');
  }
}
