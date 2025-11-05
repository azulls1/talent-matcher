# IAgentek Talent Matcher - Backend API

## 🎯 Descripción

API REST construida con FastAPI para analizar la afinidad entre CVs y descripciones de vacantes usando Inteligencia Artificial.

### Características

- ✅ Análisis de CVs (PDF o texto) con OpenAI GPT-3.5
- ✅ Matching semántico usando embeddings vectoriales
- ✅ Almacenamiento en Supabase (PostgreSQL + pgvector)
- ✅ Múltiples métodos de scoring (semántico, keywords, experiencia)
- ✅ Generación automática de recomendaciones
- ✅ API RESTful documentada con Swagger/OpenAPI
- ✅ Listo para desplegar en Railway

## 🛠️ Stack Tecnológico

- **Framework**: FastAPI 0.115.0
- **IA**: OpenAI (GPT-3.5-turbo + text-embedding-3-small)
- **Base de Datos**: Supabase (PostgreSQL + pgvector)
- **PDF Processing**: PyPDF2 + pdfplumber
- **Deploy**: Railway / Docker

## 📋 Requisitos Previos

- Python 3.11+
- OpenAI API Key
- Supabase Account
- (Opcional) Docker

## 🚀 Instalación Local

### 1️⃣ Clonar e instalar dependencias

```bash
cd backend

# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt
```

### 2️⃣ Configurar variables de entorno

```bash
# Renombrar archivo de ejemplo
mv env.example.txt .env

# Editar .env y agregar tu OPENAI_API_KEY
```

Variables requeridas en `.env`:

```env
SUPABASE_URL=https://iagenteksupabase.iagentek.com.mx
SUPABASE_ANON_KEY=tu_anon_key
SUPABASE_SERVICE_KEY=tu_service_key
OPENAI_API_KEY=sk-XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
DATABASE_URL=postgresql://postgres:password@host:5432/postgres
ENVIRONMENT=development
PORT=8000
ALLOWED_ORIGINS=http://localhost:4200
```

### 3️⃣ Configurar Base de Datos

Ejecuta los scripts SQL en orden (ver `database/README.md`):

```sql
-- En Supabase SQL Editor:
01_enable_pgvector.sql    -- Habilitar extensión
02_create_tables.sql      -- Crear tablas
03_create_functions.sql   -- Crear funciones
```

Luego crea el bucket "TalentMatcher_cvs" en Supabase Storage manualmente.

### 4️⃣ Iniciar servidor

```bash
# Desarrollo (con hot reload)
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# O directamente:
python app/main.py
```

Servidor corriendo en: **http://localhost:8000**

- **Docs (Swagger)**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 📡 Endpoints

### GET /health

Verifica el estado del servicio.

**Response:**
```json
{
  "status": "ok",
  "environment": "development",
  "timestamp": "2025-01-15T10:30:00Z"
}
```

### POST /match

Analiza la afinidad entre un CV y una vacante.

**Request (multipart/form-data):**
- `vacante_text` (string, required): Descripción de la vacante
- `cv_file` (file, optional): Archivo PDF del CV
- `cv_text` (string, optional): Texto del CV

**Response:**
```json
{
  "score_final": 0.856,
  "items": [
    {
      "metodo": "semantic_similarity",
      "score": 0.892,
      "descripcion": "Similitud semántica usando embeddings"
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
    "Considera obtener certificación en AWS",
    "Destaca tu experiencia en Python en tu CV",
    "Agrega proyectos de machine learning"
  ],
  "timestamp": "2025-01-15T10:35:00Z"
}
```

## 🏗️ Estructura del Proyecto

```
backend/
├── app/
│   ├── api/
│   │   └── endpoints.py          # Endpoints FastAPI
│   ├── core/
│   │   ├── config.py             # Configuración
│   │   └── supabase_client.py    # Cliente Supabase
│   ├── models/
│   │   └── schemas.py            # Modelos Pydantic
│   ├── services/
│   │   ├── openai_service.py     # Servicio OpenAI
│   │   ├── pdf_service.py        # Procesamiento PDF
│   │   └── matching_service.py   # Lógica de matching
│   └── main.py                   # Aplicación principal
├── database/
│   ├── 01_enable_pgvector.sql
│   ├── 02_create_tables.sql
│   ├── 03_create_functions.sql
│   └── README.md
├── requirements.txt
├── Dockerfile
├── railway.json
├── .gitignore
└── README.md
```

## 🐳 Docker

### Construcción

```bash
docker build -t iagentek-backend .
```

### Ejecución

```bash
docker run -p 8000:8000 --env-file .env iagentek-backend
```

## ☁️ Despliegue en Railway

### Opción A: Deploy desde GitHub

1. Conecta tu repositorio a Railway
2. Configura las variables de entorno
3. Railway detectará automáticamente el Dockerfile
4. Deploy automático

### Opción B: Deploy con Railway CLI

```bash
# Instalar Railway CLI
npm install -g @railway/cli

# Login
railway login

# Crear proyecto
railway init

# Agregar variables de entorno
railway variables set OPENAI_API_KEY=sk-xxx
railway variables set SUPABASE_URL=https://xxx
# ... agregar todas las variables

# Deploy
railway up
```

### Variables de Entorno en Railway

Configura en Railway Dashboard > Variables:

```
SUPABASE_URL
SUPABASE_ANON_KEY
SUPABASE_SERVICE_KEY
OPENAI_API_KEY
DATABASE_URL
ENVIRONMENT=production
ALLOWED_ORIGINS=https://tu-frontend.com
```

## 🧪 Testing

```bash
# Prueba endpoint /health
curl http://localhost:8000/health

# Prueba endpoint /match con texto
curl -X POST http://localhost:8000/match \
  -F "vacante_text=Buscamos desarrollador Python senior..." \
  -F "cv_text=Juan Pérez, 5 años de experiencia en Python..."

# Prueba endpoint /match con PDF
curl -X POST http://localhost:8000/match \
  -F "vacante_text=Buscamos desarrollador Python senior..." \
  -F "cv_file=@cv.pdf"
```

## 📊 Métricas de Scoring

### Score Final (0.0 - 1.0)

Calculado como promedio ponderado:

- **50%** Similitud Semántica (embeddings)
- **35%** Keywords Overlap (skills matching)
- **15%** Experience Match (años de experiencia)

### Interpretación

- **0.90 - 1.00**: Excelente match
- **0.80 - 0.89**: Muy buen match
- **0.70 - 0.79**: Buen match
- **0.60 - 0.69**: Match aceptable
- **< 0.60**: Match bajo

## 🔒 Seguridad

- ✅ CORS configurado
- ✅ Validación de tipos de archivo (solo PDF)
- ✅ Límite de tamaño de archivo (10MB)
- ✅ Variables de entorno para secrets
- ✅ Service key de Supabase solo en backend

## 🐛 Troubleshooting

### Error: "OpenAI API Key not found"

Verifica que `OPENAI_API_KEY` esté en tu `.env` y sea válida.

### Error: "No module named 'app'"

Asegúrate de estar en el directorio `backend` y que `app/__init__.py` exista.

### Error: "pgvector extension not found"

Ejecuta `01_enable_pgvector.sql` en Supabase SQL Editor.

### Error: "Connection to Supabase failed"

Verifica:
1. SUPABASE_URL es correcta
2. SUPABASE_SERVICE_KEY es válida
3. Tienes conexión a internet

## 📝 Logs

```bash
# Ver logs en desarrollo
# Los logs se muestran en la consola

# Ver logs en Railway
railway logs

# Filtrar logs por nivel
railway logs --level error
```

## 🚧 Próximas Mejoras

- [ ] Caché de embeddings (Redis)
- [ ] Queue system para procesamiento async (Celery)
- [ ] Rate limiting
- [ ] Autenticación JWT
- [ ] Tests unitarios y de integración
- [ ] Webhooks para notificaciones
- [ ] Análisis batch de múltiples CVs

## 📞 Soporte

Para reportar bugs o solicitar features:
- Crea un issue en el repositorio
- Contacta al equipo de IAgentek

## 📄 Licencia

Propietario: **IAgentek**. Todos los derechos reservados.

---

**Desarrollado con 🚀 por IAgentek**

