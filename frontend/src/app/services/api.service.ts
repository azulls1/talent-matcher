import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { environment } from '../../environments/environment';

@Injectable({ providedIn: 'root' })
export class ApiService {
  private http = inject(HttpClient);
  private base = environment.BACKEND_URL; // configurable por environment

  // POST /match (multipart: cv_file opcional, o campos de texto)
  match(formData: FormData) {
    return this.http.post<unknown>(`${this.base}/match`, formData);
  }

  // GET /health para verificar backend
  health() {
    return this.http.get<unknown>(`${this.base}/health`);
  }
}
