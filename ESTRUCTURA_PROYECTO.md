# 📂 Estructura del Proyecto - IAgentek Talent Matcher

## 🗂️ Vista General

```
IAGENTEK TALENT MATCHER/
│
├── 📄 LEEME_PRIMERO.txt              ← ⭐ EMPIEZA AQUÍ
├── 📄 PROYECTO_COMPLETO.md           ← Documentación completa
├── 📄 CREDENCIALES.md                ← Todas las credenciales
├── 📄 DESPLIEGUE.md                  ← Guía de deploy
├── 📄 ESTRUCTURA_PROYECTO.md         ← Este archivo
├── ⚙️ configurar.bat                 ← Script de configuración automática
│
├── 📁 frontend/                      ← ANGULAR 19 + TAILWIND
│   │
│   ├── 📄 README.md                  ← Documentación del frontend
│   ├── 📄 INICIO_RAPIDO.md           ← Guía rápida (5 min)
│   ├── 📄 CHECKLIST_FINAL.md         ← Verificación de implementación
│   ├── 📄 EMPEZAR_AQUI.txt           ← Primeros pasos
│   │
│   ├── 📁 src/
│   │   │
│   │   ├── 📁 app/
│   │   │   │
│   │   │   ├── 📁 pages/
│   │   │   │   └── 📁 match/         ← Página principal de matching
│   │   │   │       ├── match.component.ts
│   │   │   │       ├── match.component.html
│   │   │   │       └── match.component.css
│   │   │   │
│   │   │   ├── 📁 services/
│   │   │   │   └── api.service.ts    ← Servicio para consumir backend
│   │   │   │
│   │   │   ├── app.component.ts
│   │   │   ├── app.component.html
│   │   │   ├── app.config.ts         ← Configuración (HttpClient)
│   │   │   └── app.routes.ts         ← Rutas de la aplicación
│   │   │
│   │   ├── 📁 environments/
│   │   │   ├── environment.ts        ← Dev (localhost:8000)
│   │   │   └── environment.prod.ts   ← Prod (Railway URL)
│   │   │
│   │   ├── index.html                ← HTML principal
│   │   ├── main.ts                   ← Bootstrap de Angular
│   │   └── styles.css                ← Estilos globales + Tailwind
│   │
│   ├── angular.json                  ← Configuración de Angular CLI
│   ├── package.json                  ← Dependencias npm
│   ├── tailwind.config.js            ← Configuración de Tailwind
│   ├── postcss.config.js             ← PostCSS para Tailwind
│   └── tsconfig.json                 ← TypeScript config
│
└── 📁 backend/                       ← FASTAPI + OPENAI + SUPABASE
    │
    ├── 📄 README.md                  ← Documentación del backend
    ├── 📄 INICIO_RAPIDO.md           ← Guía rápida (5 min)
    ├── 🐍 test_api.py                ← Script de pruebas
    ├── 📄 env.example.txt            ← Ejemplo de .env (renombrar a .env)
    │
    ├── 📁 app/                       ← Código de la aplicación
    │   │
    │   ├── 📁 api/
    │   │   └── endpoints.py          ← Endpoints /health y /match
    │   │
    │   ├── 📁 core/
    │   │   ├── config.py             ← Variables de entorno
    │   │   └── supabase_client.py    ← Cliente de Supabase
    │   │
    │   ├── 📁 models/
    │   │   └── schemas.py            ← Modelos Pydantic
    │   │
    │   ├── 📁 services/
    │   │   ├── openai_service.py     ← GPT-3.5 + Embeddings
    │   │   ├── pdf_service.py        ← Procesamiento de PDFs
    │   │   └── matching_service.py   ← Lógica principal de matching
    │   │
    │   ├── 📁 utils/                 ← Utilidades (vacío por ahora)
    │   │
    │   └── main.py                   ← Aplicación FastAPI principal
    │
    ├── 📁 database/                  ← Scripts SQL
    │   ├── 📄 README.md              ← Guía de base de datos
    │   ├── 01_enable_pgvector.sql    ← Habilitar extensión pgvector
    │   ├── 02_create_tables.sql      ← Crear tablas (cvs, vacantes, matches)
    │   ├── 03_create_functions.sql   ← Crear funciones y triggers
    │   └── 04_setup_storage.sql      ← Instrucciones de storage
    │
    ├── requirements.txt              ← Dependencias Python
    ├── Dockerfile                    ← Para deploy en Railway/Docker
    ├── railway.json                  ← Configuración de Railway
    ├── Procfile                      ← Para Heroku (alternativo)
    └── .gitignore                    ← Archivos a ignorar en Git
```

---

## 🎯 Archivos Clave por Función

### 🚀 Inicio Rápido
1. `LEEME_PRIMERO.txt` - Lee esto primero
2. `configurar.bat` - Script automático de configuración
3. `backend/INICIO_RAPIDO.md` - Configurar backend en 5 min
4. `frontend/INICIO_RAPIDO.md` - Configurar frontend en 5 min

### 📚 Documentación
- `PROYECTO_COMPLETO.md` - Vista general completa
- `backend/README.md` - Documentación técnica del backend
- `frontend/README.md` - Documentación técnica del frontend
- `backend/database/README.md` - Guía de base de datos

### 🔐 Configuración
- `CREDENCIALES.md` - Todas las credenciales (Supabase, OpenAI)
- `backend/.env` - Variables de entorno del backend (⚠️ crear desde env.example.txt)
- `frontend/src/environments/` - URLs del backend

### 🚢 Despliegue
- `DESPLIEGUE.md` - Guía completa de deploy
- `backend/Dockerfile` - Docker para backend
- `backend/railway.json` - Config de Railway

### 🗄️ Base de Datos
- `backend/database/01_enable_pgvector.sql` - Paso 1
- `backend/database/02_create_tables.sql` - Paso 2
- `backend/database/03_create_functions.sql` - Paso 3
- `backend/database/04_setup_storage.sql` - Paso 4

### 🧪 Testing
- `backend/test_api.py` - Script de pruebas automáticas
- `http://localhost:8000/docs` - Swagger UI (interactivo)

---

## 🔄 Flujo de Datos

```
┌─────────────┐
│   Usuario   │
│  (Browser)  │
└──────┬──────┘
       │ 1. Sube CV + Pega Vacante
       ▼
┌─────────────┐
│  FRONTEND   │  Angular 19 + Tailwind
│ localhost   │  http://localhost:4200
│   :4200     │
└──────┬──────┘
       │ 2. POST /match
       ▼
┌─────────────┐
│   BACKEND   │  FastAPI
│ localhost   │  http://localhost:8000
│   :8000     │
└──────┬──────┘
       │ 3. Extrae texto del PDF
       ▼
┌─────────────┐
│   OpenAI    │  GPT-3.5 + Embeddings
│     API     │  • Analiza CV
│             │  • Analiza Vacante
│             │  • Genera embeddings
│             │  • Recomendaciones
└──────┬──────┘
       │ 4. Calcula scores
       ▼
┌─────────────┐
│  MATCHING   │  matching_service.py
│   SERVICE   │  • Cosine similarity
│             │  • Keywords overlap
│             │  • Experience match
└──────┬──────┘
       │ 5. Guarda resultados
       ▼
┌─────────────┐
│  SUPABASE   │  PostgreSQL + pgvector
│   Database  │  • Tabla: matches
│   Storage   │  • Bucket: cvs
└──────┬──────┘
       │ 6. Respuesta JSON
       ▼
┌─────────────┐
│  FRONTEND   │  Muestra:
│             │  • Score final
│             │  • Detalle por método
│             │  • Recomendaciones
└─────────────┘
```

---

## 📊 Tablas de Base de Datos

### Tabla: `cvs`
Almacena CVs analizados
```
- id (UUID)
- filename (VARCHAR)
- text_content (TEXT)
- embedding (VECTOR 1536)
- skills (JSONB)
- experience_years (INTEGER)
- education (JSONB)
- languages (JSONB)
- certifications (JSONB)
- summary (TEXT)
- created_at (TIMESTAMP)
```

### Tabla: `vacantes`
Almacena descripciones de puestos
```
- id (UUID)
- title (VARCHAR)
- description (TEXT)
- embedding (VECTOR 1536)
- required_skills (JSONB)
- preferred_skills (JSONB)
- experience_required (INTEGER)
- education_required (JSONB)
- responsibilities (JSONB)
- summary (TEXT)
- status (VARCHAR)
- created_at (TIMESTAMP)
```

### Tabla: `matches`
Almacena resultados de análisis
```
- id (UUID)
- cv_id (UUID FK)
- vacante_id (UUID FK)
- cv_text (TEXT)
- vacante_text (TEXT)
- score (DECIMAL)
- cv_embedding (VECTOR 1536)
- jd_embedding (VECTOR 1536)
- semantic_score (DECIMAL)
- keywords_score (DECIMAL)
- experience_score (DECIMAL)
- recommendations (JSONB)
- metadata (JSONB)
- created_at (TIMESTAMP)
```

---

## 🔌 Endpoints de la API

### `GET /`
Endpoint raíz de la API
```json
{
  "message": "IAgentek Talent Matcher API",
  "version": "1.0.0",
  "status": "running",
  "docs": "/docs"
}
```

### `GET /health`
Verifica estado del servicio
```json
{
  "status": "ok",
  "environment": "development",
  "timestamp": "2025-01-15T10:00:00Z"
}
```

### `POST /match`
Analiza afinidad CV ↔ Vacante

**Parámetros (multipart/form-data):**
- `vacante_text` (string, requerido)
- `cv_file` (file PDF, opcional)
- `cv_text` (string, opcional)

**Respuesta:**
```json
{
  "score_final": 0.856,
  "items": [
    {
      "metodo": "semantic_similarity",
      "score": 0.892,
      "descripcion": "Similitud semántica"
    },
    {
      "metodo": "keywords_overlap",
      "score": 0.834,
      "descripcion": "Coincidencia de habilidades"
    },
    {
      "metodo": "experience_match",
      "score": 0.800,
      "descripcion": "Coincidencia de experiencia"
    }
  ],
  "recomendaciones": [
    "Considera certificación en AWS",
    "Destaca experiencia en Python"
  ],
  "timestamp": "2025-01-15T10:35:00Z"
}
```

---

## 🛠️ Tecnologías por Componente

### Frontend
```
Angular 19.2.0 ─┬─ Framework principal
                ├─ Standalone components (sin módulos)
                ├─ Signals (nueva API de reactividad)
                └─ TypeScript 5.7.2

Tailwind CSS 3.x ─┬─ Sistema de estilos principal
                  ├─ Dark mode support
                  └─ JIT compiler

Bootstrap 5.3.3 ── Grid system y utilidades

Tooling ─────────┬─ ESLint (linter)
                 ├─ Prettier (formatter)
                 ├─ Husky (git hooks)
                 └─ lint-staged (pre-commit)
```

### Backend
```
FastAPI 0.115.0 ─┬─ Framework web async
                 ├─ OpenAPI/Swagger docs
                 ├─ Pydantic validation
                 └─ CORS middleware

OpenAI API ──────┬─ GPT-3.5-turbo (análisis)
                 └─ text-embedding-3-small (1536D)

PDF Processing ──┬─ PyPDF2 (extracción rápida)
                 └─ pdfplumber (extracción precisa)

Database ────────┬─ Supabase PostgreSQL
                 ├─ pgvector (vectores)
                 └─ HNSW indices (búsqueda)

Python 3.11+ ────┬─ Type hints
                 └─ Async/await
```

### Infraestructura
```
Supabase ────────┬─ PostgreSQL database
                 ├─ pgvector extension
                 ├─ Storage (S3-compatible)
                 └─ RESTful API

Railway ──────────┬─ Backend hosting
                 ├─ Dockerfile deploy
                 └─ Env variables

Netlify ──────────┬─ Frontend hosting
                 ├─ CDN global
                 └─ HTTPS automático
```

---

## 📈 Tamaños Aproximados

```
frontend/
├── node_modules/      ~500 MB (después de npm install)
├── dist/              ~2-3 MB (después de build)
└── src/               ~500 KB (código fuente)

backend/
├── venv/              ~200 MB (después de pip install)
├── app/               ~100 KB (código fuente)
└── database/          ~20 KB (scripts SQL)

Total del proyecto:    ~700 MB (con dependencias)
Total código fuente:   ~1 MB (sin dependencias)
```

---

## ⏱️ Tiempos de Ejecución

```
CONFIGURACIÓN INICIAL:
├── Scripts SQL                    ~2 min
├── Backend (pip install)          ~3 min
├── Frontend (npm install)         ~3 min
├── Configurar .env               ~1 min
└── Total                          ~10 min

DESARROLLO:
├── Backend startup                ~5 seg
├── Frontend startup               ~10 seg
└── Hot reload (cambios)           ~1-3 seg

ANÁLISIS (por match):
├── Extracción PDF                 ~0.5 seg
├── Análisis GPT-3.5               ~2-4 seg
├── Generación embeddings          ~1-2 seg
├── Cálculo scores                 ~0.1 seg
├── Recomendaciones                ~2-3 seg
├── Guardar en BD                  ~0.2 seg
└── Total                          ~6-10 seg

BUILD PRODUCCIÓN:
├── Backend (docker build)         ~5 min
├── Frontend (npm run build)       ~30 seg
└── Deploy (Railway/Netlify)       ~3-5 min
```

---

## 💾 Espacio en Base de Datos

```
Por cada análisis (~match):
├── match record                   ~2 KB
├── CV embedding (1536D)           ~6 KB
├── JD embedding (1536D)           ~6 KB
├── Metadata JSON                  ~1 KB
└── Total                          ~15 KB

1000 análisis ≈ 15 MB
10,000 análisis ≈ 150 MB
100,000 análisis ≈ 1.5 GB
```

---

## 🎯 Comandos Más Usados

### Backend
```bash
# Desarrollo
cd backend
python app/main.py

# Test
python test_api.py

# Instalar dependencias
pip install -r requirements.txt

# Ver logs
# (se muestran en consola)
```

### Frontend
```bash
# Desarrollo
cd frontend
npm start

# Build producción
npm run build

# Lint
npm run lint

# Format
npm run format

# Validación completa
npm run check
```

### Base de Datos
```bash
# Conectar con psql
psql "postgresql://postgres:YOUR_DB_PASSWORD@db.iagenteksupabase.iagentek.com.mx:5432/postgres"

# Ver tablas
\dt

# Ver funciones
\df search_*

# Salir
\q
```

---

**Última actualización**: Enero 2025
**Versión**: 1.0.0

