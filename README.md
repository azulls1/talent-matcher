# IAgentek Talent Matcher

**Plataforma de analisis inteligente de CVs con IA avanzada**

Sistema enterprise para matching automatizado de candidatos con vacantes usando GPT-4o Vision, analisis semantico avanzado y algoritmos de matching inteligente.

---

## Caracteristicas Principales

### Inteligencia Artificial Avanzada
- **GPT-4o Vision** - Analisis de imagenes/logos en CVs
- **GPT-3.5-turbo** - Procesamiento de texto y analisis
- **Text-Embedding-ada-002** - Busqueda semantica vectorial
- **Resumen Ejecutivo IA** - Sintesis personalizada por candidato

### Analisis Multi-Fuente
- Extraccion de texto de PDFs
- Deteccion de tecnologias en imagenes
- Scraping automatico de GitHub (repos, lenguajes)
- Scraping automatico de Portfolio/Website
- Analisis de experiencia desde fechas

### Matching Avanzado (V4.0)
- **Fuzzy Matching** - Levenshtein Distance
- **TF-IDF** - Ponderacion por importancia
- **Taxonomy Masiva** - 1000+ terminos, 60+ categorias
- **Semantic Search** - Embeddings vectoriales
- **Bonuses Inteligentes** - Experiencia, coverage, seniority

### Frontend Premium
- Diseno moderno (Dark Blue + Gold)
- Glassmorphism UI
- Drag & Drop para CVs
- Perfil detallado del candidato
- Animaciones y efectos suaves
- Responsive design

### Seguridad Enterprise
- Proteccion de credenciales
- Sanitizacion automatica de logs
- CORS restrictivo
- API Key authentication
- Rate limiting
- Docs deshabilitadas en produccion
- Usuario no-root en Docker

---

## URLs de Produccion

| Servicio | URL |
|----------|-----|
| **Frontend** | https://talentmatcher.iagentek.com.mx |
| **Backend API** | https://talentmatcher-api.iagentek.com.mx |

---

## Arquitectura

```
                        ┌─────────────┐
                        │   USUARIOS  │
                        └──────┬──────┘
                               │ HTTPS
                               ▼
                        ┌─────────────┐
                        │   TRAEFIK   │
                        │  (Reverse   │
                        │   Proxy +   │
                        │   SSL/TLS)  │
                        └──────┬──────┘
                               │
                 ┌─────────────┴─────────────┐
                 │                           │
                 ▼                           ▼
   ┌──────────────────────┐   ┌──────────────────────┐
   │      FRONTEND        │   │      BACKEND API     │
   │    Angular 19        │   │      FastAPI          │
   │    Tailwind CSS      │   │      Python 3.13      │
   │    Nginx             │   │      Port 8100        │
   │                      │   └──────────┬───────────┘
   │  talentmatcher.      │              │
   │  iagentek.com.mx     │       ┌──────┴──────┐
   └──────────────────────┘       │             │
                                  ▼             ▼
                           ┌──────────┐  ┌──────────┐
                           │  REDIS   │  │ SUPABASE │
                           │  Cache   │  │ PostgreSQL│
                           │          │  │ pgvector │
                           └──────────┘  │ Storage  │
                                         └──────────┘
```

---

## Tecnologias

### Backend
- FastAPI 0.109.0
- OpenAI API (GPT-4o, GPT-3.5, Embeddings)
- Supabase (PostgreSQL + pgvector)
- Redis 7 (cache + rate limiting)
- PyPDF2 + pdfplumber
- BeautifulSoup4 + aiohttp
- Rapidfuzz
- Pydantic

### Frontend
- Angular 19
- TypeScript 5.7
- Tailwind CSS 3.4
- RxJS

### Database
- PostgreSQL 15
- pgvector (busqueda vectorial)
- Supabase Storage

### Infraestructura
- Docker + Docker Swarm
- Traefik (reverse proxy + SSL)
- Redis 7 Alpine

---

## Inicio Rapido

### Requisitos
```
- Node.js 18+
- Python 3.13+
- Docker + Docker Compose
- Cuenta Supabase
- API Key de OpenAI
```

### Desarrollo Local

```bash
# Clonar repositorio
git clone https://github.com/azulls1/talent-matcher.git
cd talent-matcher

# Configurar backend
cd backend
cp env.example.txt .env
# Editar .env con tus credenciales

# Levantar con Docker Compose (desarrollo local)
cd ..
docker-compose -f docker-compose.local.yml up --build
```

**URLs locales:**
| Servicio | URL |
|----------|-----|
| Frontend | http://localhost:4300 |
| Backend API | http://localhost:8100 |
| Redis | localhost:6380 |

### Configurar Base de Datos

```sql
-- En Supabase SQL Editor, ejecutar en orden:
1. backend/database/01_enable_pgvector.sql
2. backend/database/02_create_tables.sql
3. backend/database/03_create_functions.sql
4. backend/database/04_create_storage_bucket.sql
5. backend/database/05_storage_rls_policies.sql
```

---

## Despliegue en Produccion

### Docker Swarm (Recomendado)

```bash
# Crear red externa
docker network create --driver overlay iagenteknet

# Desplegar stack
docker stack deploy -c docker-compose.yml talentmatcher
```

Traefik se encarga automaticamente de:
- Routing por dominio
- Certificados SSL (Let's Encrypt)
- CORS headers
- Load balancing

### Variables de Entorno Requeridas

```env
# Supabase
SUPABASE_URL=https://tu-proyecto.supabase.co
SUPABASE_ANON_KEY=tu-anon-key
SUPABASE_SERVICE_KEY=tu-service-key
DATABASE_URL=postgresql://...

# OpenAI
OPENAI_API_KEY=sk-...

# Seguridad
API_KEY=tu-api-key-segura
ALLOWED_ORIGINS=https://talentmatcher.iagentek.com.mx

# Opcional
RATE_LIMIT=10/minute
MAX_FILE_SIZE_MB=10
```

---

## Flujo de Analisis

```
1. Usuario sube CV (PDF o texto)
   ↓
2. Extraccion de texto del PDF
   ↓
3. GPT-4o Vision analiza imagenes → +N skills
   ↓
4. GPT-3.5 analiza texto del CV → +N skills
   ↓
5. Sistema detecta URLs (GitHub/Portfolio)
   ↓
6. Scraping automatico → +N skills
   ↓
7. Categorizacion dinamica de skills
   ↓
8. GPT-3.5 analiza Job Description
   ↓
9. Matching V4.0: Fuzzy + TF-IDF + Taxonomy
   ↓
10. GPT-3.5 genera Resumen Ejecutivo
    ↓
11. Resultados completos + Guardado en Supabase
```

---

## Estructura del Proyecto

```
talent-matcher/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI entry point
│   │   ├── api/endpoints.py     # API routes
│   │   ├── services/            # Business logic
│   │   └── models/              # Pydantic models
│   ├── database/                # SQL migration scripts
│   ├── Dockerfile               # Production build
│   ├── Dockerfile.local         # Development build
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── app/                 # Angular components
│   │   └── environments/        # Environment configs
│   ├── nginx.conf               # SPA routing
│   ├── Dockerfile               # Production build
│   └── Dockerfile.local         # Development build
├── docker-compose.yml           # Production (Docker Swarm + Traefik)
├── docker-compose.local.yml     # Local development
└── README.md
```

---

## API Endpoints

| Metodo | Endpoint | Descripcion |
|--------|----------|-------------|
| `GET` | `/` | Root - info del servicio |
| `GET` | `/health` | Health check |
| `POST` | `/match` | Matching CV vs Job Description |

### Ejemplo de uso

```bash
curl -X POST https://talentmatcher-api.iagentek.com.mx/match \
  -H "X-API-Key: tu-api-key" \
  -F "cv=@curriculum.pdf" \
  -F "job_description=Se busca desarrollador Python..."
```

---

## Documentacion Adicional

| Archivo | Descripcion |
|---------|-------------|
| `SEGURIDAD.md` | Medidas de seguridad |
| `LISTO_PARA_PRODUCCION.md` | Resumen de despliegue |
| `DESPLIEGUE_PRODUCCION.md` | Guia completa de despliegue |
| `CHECKLIST_DESPLIEGUE.md` | Checklist interactivo |

---

## Licencia

Propietario: Samael Hernandez
Email: azull.samael@gmail.com
Website: iagentek.com.mx

---

Desarrollado por **Samael Hernandez** | Powered by OpenAI GPT-4o Vision + FastAPI + Angular 19 + Supabase
