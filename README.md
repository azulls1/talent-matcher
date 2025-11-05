# 🚀 IAgentek Talent Matcher

**Plataforma de análisis inteligente de CVs con IA avanzada**

Sistema enterprise para matching automatizado de candidatos con vacantes usando GPT-4o Vision, análisis semántico avanzado y algoritmos de matching inteligente.

---

## ✨ **CARACTERÍSTICAS PRINCIPALES**

### 🤖 **Inteligencia Artificial Avanzada:**
- ✅ **GPT-4o Vision** - Análisis de imágenes/logos en CVs
- ✅ **GPT-3.5-turbo** - Procesamiento de texto y análisis
- ✅ **Text-Embedding-ada-002** - Búsqueda semántica vectorial
- ✅ **Resumen Ejecutivo IA** - Síntesis personalizada por candidato

### 🔍 **Análisis Multi-Fuente:**
- ✅ Extracción de texto de PDFs
- ✅ Detección de tecnologías en imágenes
- ✅ Scraping automático de GitHub (repos, lenguajes)
- ✅ Scraping automático de Portfolio/Website
- ✅ Análisis de experiencia desde fechas

### 📊 **Matching Avanzado (V4.0):**
- ✅ **Fuzzy Matching** - Levenshtein Distance
- ✅ **TF-IDF** - Ponderación por importancia
- ✅ **Taxonomy Masiva** - 1000+ términos, 60+ categorías
- ✅ **Semantic Search** - Embeddings vectoriales
- ✅ **Bonuses Inteligentes** - Experiencia, coverage, seniority

### 🎨 **Frontend Premium 2025:**
- ✅ Diseño moderno (Dark Blue + Gold)
- ✅ Glassmorphism UI
- ✅ Drag & Drop para CVs
- ✅ Perfil detallado del candidato
- ✅ Animaciones y efectos suaves
- ✅ Responsive design

### 🌍 **Versatilidad Universal:**
- ✅ Funciona para **cualquier industria**
- ✅ Funciona para **cualquier candidato**
- ✅ Con o sin URLs en el CV
- ✅ Con o sin imágenes
- ✅ Flexible y adaptativo

### 🔐 **Seguridad Enterprise:**
- ✅ Protección de credenciales
- ✅ Sanitización automática de logs
- ✅ Sin exposición de datos sensibles
- ✅ Validación de inputs
- ✅ CORS restrictivo
- ✅ Docs deshabilitadas en producción

---

## 📋 **INICIO RÁPIDO**

### **1. Requisitos:**
```
- Node.js 18+ (solo para frontend)
- Python 3.13+
- Cuenta Supabase
- API Key de OpenAI
```

### **2. Configurar Backend:**
```bash
cd backend
cp env.example.txt .env
# Editar .env con tus credenciales
pip install -r requirements.txt
python -m app.main
```

### **3. Configurar Frontend:**
```bash
cd frontend
npm install
npm start
```

### **4. Configurar Base de Datos:**
```sql
-- En Supabase SQL Editor, ejecutar en orden:
1. backend/database/01_enable_pgvector.sql
2. backend/database/02_create_tables.sql
3. backend/database/03_create_functions.sql
4. backend/database/04_create_storage_bucket.sql
5. backend/database/05_storage_rls_policies.sql
```

📖 **Guías Detalladas:**
- `LISTO_PARA_PRODUCCION.md` - Despliegue completo
- `DESPLIEGUE_PRODUCCION.md` - Guía paso a paso
- `SEGURIDAD.md` - Medidas de seguridad

---

## 🏗️ **ARQUITECTURA**

```
┌─────────────┐
│   USUARIOS  │
└──────┬──────┘
       │
       ▼
┌─────────────────┐         ┌───────────────┐
│   FRONTEND      │◄────────│   BACKEND     │
│   Angular 19    │  API    │   FastAPI     │
│   Tailwind CSS  │         │   Python 3.13 │
└─────────────────┘         └───────┬───────┘
                                    │
                                    ▼
                            ┌──────────────┐
                            │   DATABASE   │
                            │   Supabase   │
                            │   PostgreSQL │
                            │   + pgvector │
                            └──────────────┘
```

---

## 🛠️ **TECNOLOGÍAS**

### **Backend:**
- FastAPI 0.109.0
- OpenAI API (GPT-4o, GPT-3.5, Embeddings)
- Supabase (PostgreSQL + pgvector)
- PyPDF2 + pdfplumber
- BeautifulSoup4 + aiohttp
- Rapidfuzz
- Pydantic

### **Frontend:**
- Angular 19
- TypeScript 5.7
- Tailwind CSS 3.4
- RxJS

### **Database:**
- PostgreSQL 15
- pgvector (búsqueda vectorial)
- Supabase Storage

---

## 📊 **FLUJO DE ANÁLISIS**

```
1. Usuario sube CV (PDF o texto)
   ↓
2. Extracción de texto del PDF
   ↓
3. GPT-4o Vision analiza imágenes → +N skills
   ↓
4. GPT-3.5 analiza texto del CV → +N skills
   ↓
5. Sistema detecta URLs (GitHub/Portfolio)
   ↓
6. Scraping automático → +N skills
   ↓
7. Categorización dinámica de skills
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

## 🔐 **SEGURIDAD**

Ver `SEGURIDAD.md` para detalles completos.

### **Protecciones Implementadas:**
- ✅ Variables de entorno para todas las credenciales
- ✅ Sanitización automática de logs (API keys, emails, teléfonos)
- ✅ Validación de credenciales al inicio
- ✅ CORS restrictivo
- ✅ Docs deshabilitadas en producción
- ✅ Mensajes de error genéricos
- ✅ .gitignore estricto
- ✅ Usuario no-root en Docker

---

## 📚 **DOCUMENTACIÓN**

```
README.md                      - Este archivo
SEGURIDAD.md                   - Medidas de seguridad
LISTO_PARA_PRODUCCION.md      - Resumen de despliegue
DESPLIEGUE_PRODUCCION.md      - Guía completa de despliegue
DESPLIEGUE_RAPIDO.txt         - Guía visual rápida
CHECKLIST_DESPLIEGUE.md       - Checklist interactivo
PROYECTO_COMPLETO_FINAL.md    - Características completas
CREDENCIALES.md               - Template de credenciales
```

---

## 🚀 **DESPLIEGUE**

### **Producción Recomendada:**

```
Frontend:  Hostinger (o cualquier hosting estático)
Backend:   Railway / VPS + Docker
Database:  Supabase (PostgreSQL + Storage)
```

Ver `LISTO_PARA_PRODUCCION.md` para instrucciones completas.

---

## 📝 **LICENCIA**

Propietario: Samael Hernández  
Email: azull.samael@gmail.com  
Website: iagentek.com

---

## 🎯 **CARACTERÍSTICAS DESTACADAS**

### **1. Score Balanceado y Humano:**
```
El sistema matchea como un reclutador humano:
- Da crédito parcial por skills similares
- Considera experiencia relevante
- Bonifica candidatos completos
- Detecta seniority
```

### **2. Universal para Cualquier Industria:**
```
Tech, Finanzas, Salud, Legal, Marketing, HR, 
Manufacturing, Education, Retail, etc.
```

### **3. Análisis Completo:**
```
- Contact Info
- Skills (categorizadas)
- Experience (años + detalles)
- Education
- Languages
- Certifications
- URLs enriquecidas
- Resumen ejecutivo IA
```

### **4. Performance:**
```
- Análisis: ~15-20 segundos
- Matching: Sub-segundo
- Storage: Supabase (escalable)
- Frontend: Optimizado (cache, compression)
```

---

## 🤝 **CONTRIBUCIONES**

Este es un proyecto propietario. Para consultas o colaboraciones:

📧 azull.samael@gmail.com  
🌐 iagentek.com

---

## 🎉 **ESTADO DEL PROYECTO**

```
✅ Desarrollo: COMPLETO
✅ Testing: COMPLETO
✅ Seguridad: BLINDADO
✅ Documentación: COMPLETA
✅ Listo para Producción: SÍ
```

---

**Desarrollado por Samael Hernández**  
Powered by OpenAI GPT-4o Vision + FastAPI + Angular 19 + Supabase

