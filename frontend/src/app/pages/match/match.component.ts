import { Component, OnInit, OnDestroy, HostListener, inject } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ApiService } from '../../services/api.service';

interface CandidateInfo {
  name?: string;
  email?: string;
  phone?: string;
  location?: string;
  linkedin?: string;
  github?: string;
  portfolio?: string;
  website?: string;
  skills?: string[];
  experience_years?: number;
  experience_details?: string[];
  education?: string[];
  languages?: string[];
  certifications?: string[];
  summary?: string;
  skills_by_category?: { [key: string]: string[] };
}

interface MatchResult {
  score_final: number;
  items?: { metodo: string; score: number }[];
  recomendaciones?: string[];
  executive_summary?: string;  // Resumen ejecutivo generado por IA
  candidate_info?: CandidateInfo;
}

interface Particle {
  x: number;
  delay: number;
}

@Component({
  standalone: true,
  selector: 'app-match',
  imports: [CommonModule, FormsModule],
  templateUrl: './match.component.html',
  styleUrls: ['./match.component.css'],
})
export class MatchComponent implements OnInit {
  private api = inject(ApiService);

  // Exponer Array al template para usar Array.isArray()
  Array = Array;

  jdText = '';
  cvText = '';
  file?: File;
  loading = false;
  result: MatchResult | null = null;
  particles: Particle[] = [];
  showHelpModal = false;
  isDragging = false;
  private dragCounter = 0;

  // Prevenir que el navegador abra archivos al soltar fuera de la zona
  @HostListener('window:dragover', ['$event']) onWindowDragOver(e: DragEvent) {
    e.preventDefault();
  }
  @HostListener('window:drop', ['$event']) onWindowDrop(e: DragEvent) {
    e.preventDefault();
  }

  ngOnInit(): void {
    this.particles = Array.from({ length: 20 }, () => ({
      x: Math.random() * 100,
      delay: Math.random() * 10,
    }));
  }

  toggleHelp() {
    this.showHelpModal = !this.showHelpModal;
  }

  showInfo(event: Event) {
    event.preventDefault();
    this.showHelpModal = true;
  }

  onFile(e: Event) {
    const input = e.target as HTMLInputElement;
    if (input.files?.length) {
      this.file = input.files[0];
      // Limpiar el texto del CV si se sube un archivo
      this.cvText = '';
    }
  }

  onDragEnter(e: DragEvent) {
    e.preventDefault();
    e.stopPropagation();
    this.dragCounter++;
    this.isDragging = true;
  }

  onDragOver(e: DragEvent) {
    e.preventDefault();
    e.stopPropagation();
  }

  onDragLeave(e: DragEvent) {
    e.preventDefault();
    e.stopPropagation();
    this.dragCounter--;
    if (this.dragCounter <= 0) {
      this.dragCounter = 0;
      this.isDragging = false;
    }
  }

  onDrop(e: DragEvent) {
    e.preventDefault();
    e.stopPropagation();
    this.dragCounter = 0;
    this.isDragging = false;

    const files = e.dataTransfer?.files;
    if (files && files.length > 0) {
      const droppedFile = files[0];

      if (droppedFile.type === 'application/pdf') {
        this.file = droppedFile;
        this.cvText = '';
      } else {
        alert('Solo se permiten archivos PDF.');
      }
    }
  }

  limpiarTodo() {
    // Limpiar todos los campos y resultados
    this.jdText = '';
    this.cvText = '';
    this.file = undefined;
    this.result = null;
    this.loading = false;
    
    // Limpiar el input de archivo
    const fileInput = document.querySelector('input[type="file"]') as HTMLInputElement;
    if (fileInput) {
      fileInput.value = '';
    }
    
    // Scroll al inicio
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }

  calcular() {
    // Validaciones
    if (!this.jdText.trim()) {
      alert('⚠️ Por favor, pega la descripción de la vacante');
      return;
    }

    if (!this.file && !this.cvText.trim()) {
      alert('⚠️ Por favor, sube un PDF o pega el texto del CV');
      return;
    }

    // Preparar datos
    const fd = new FormData();
    fd.append('vacante_text', this.jdText);

    if (this.file) {
      fd.append('cv_file', this.file);
    } else if (this.cvText) {
      fd.append('cv_text', this.cvText);
    }

    // Limpiar resultado anterior
    this.result = null;
    this.loading = true;

    // Llamar al backend
    this.api.match(fd).subscribe({
      next: (resp) => {
        this.result = resp as MatchResult;
        this.loading = false;

        // Scroll suave a los resultados
        setTimeout(() => {
          const resultsElement = document.querySelector('.results-container');
          if (resultsElement) {
            resultsElement.scrollIntoView({ behavior: 'smooth', block: 'start' });
          }
        }, 100);
      },
      error: (err) => {
        alert('Error al procesar la solicitud. Intente nuevamente.');
        this.loading = false;
      },
    });
  }

  getScoreText(score: number): string {
    const percentage = score * 100;

    if (percentage >= 90) {
      return '🌟 ¡MATCH EXCEPCIONAL! Candidato altamente recomendado';
    } else if (percentage >= 80) {
      return '🎯 EXCELENTE MATCH - Muy buena compatibilidad';
    } else if (percentage >= 70) {
      return '✅ BUEN MATCH - Candidato compatible';
    } else if (percentage >= 60) {
      return '👍 MATCH ACEPTABLE - Revisar recomendaciones';
    } else if (percentage >= 50) {
      return '⚠️ MATCH REGULAR - Considerar con cuidado';
    } else {
      return '❌ MATCH BAJO - Candidato no ideal para la posición';
    }
  }

  // Obtener categorías de skills
  getSkillCategories(): string[] {
    if (!this.result?.candidate_info?.skills_by_category) {
      return [];
    }
    return Object.keys(this.result.candidate_info.skills_by_category);
  }

  // Traducir nombres técnicos a nombres amigables
  getMethodName(metodo: string): string {
    const translations: { [key: string]: string } = {
      'semantic_similarity': '🧠 Análisis de Contexto IA',
      'keywords_overlap': '🎯 Coincidencia de Habilidades',
      'experience_match': '📅 Años de Experiencia'
    };
    return translations[metodo] || metodo;
  }

  // Descripción amigable del método
  getMethodDescription(metodo: string): string {
    const descriptions: { [key: string]: string } = {
      'semantic_similarity': 'Análisis profundo del significado y contexto usando Inteligencia Artificial',
      'keywords_overlap': 'Coincidencia entre habilidades técnicas requeridas y las del candidato',
      'experience_match': 'Comparación de años de experiencia requeridos vs. experiencia del candidato'
    };
    return descriptions[metodo] || '';
  }
}
