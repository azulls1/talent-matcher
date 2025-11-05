# 🎯 IAgentek Talent Matcher - Sistema Inteligente de Matching CV-Vacantes

> **Sistema profesional de análisis de CVs y vacantes usando IA (GPT-3.5, GPT-4 Vision) con Angular 19 + FastAPI + Supabase**

---

## 📋 **ÍNDICE**

1. [Características](#características)
2. [Tecnologías](#tecnologías)
3. [Requisitos Previos](#requisitos-previos)
4. [Instalación Rápida](#instalación-rápida)
5. [Configuración](#configuración)
6. [Estructura del Proyecto](#estructura-del-proyecto)
7. [Documentación Técnica](#documentación-técnica)
8. [Despliegue](#despliegue)

---

## ✨ **CARACTERÍSTICAS**

### **🧠 Análisis Inteligente con IA**
- **GPT-3.5 Turbo**: Extracción estructurada de información de CVs y vacantes
- **GPT-4 Vision**: Análisis de imágenes en CVs (logos, certificaciones, skills visuales)
- **OpenAI Embeddings**: Similitud semántica avanzada
- **Temperature=0.0**: Análisis determinístico y consistente

### **🎯 Sistema de Matching Humano y Flexible**
- **Crédito Parcial**: No es binario (0 o 100%), reconoce similitudes (60-85%)
- **Matching Semántico**: "Scrum Master" coincide con "Scrum", "Agile"
- **Bonus por Experiencia**: +15% si tiene 5+ años de experiencia
- **Bonus por Skills Extra**: +20% si tiene más habilidades de las requeridas
- **Boost por Alto Match**: +15% si cumple 70%+ de requisitos core

### **📊 Triple Sistema de Evaluación**
1. **Análisis de Contexto IA** (45%): Similitud semántica del perfil completo
2. **Coincidencia de Habilidades** (35%): Match exacto, parcial y semántico de skills
3. **Años de Experiencia** (20%): Comparación de trayectoria profesional

### **🌐 Sistema Versátil para TODAS las Industrias**
- Tecnología, Salud, Marketing, Finanzas, Diseño, Ingeniería, etc.
- Categorización dinámica de skills usando IA
- Prompts adaptativos según el perfil detectado

### **👤 Perfil Completo del Candidato**
- Información de contacto (nombre, email, teléfono, ubicación)
- Enlaces profesionales (LinkedIn, GitHub, Portfolio, Website)
- Resumen profesional generado por IA
- Skills categorizadas dinámicamente
- Experiencia laboral detallada con años totales
- Educación, idiomas y certificaciones

### **🎨 Diseño Premium 2025**
- Dark mode con azul marino y dorado
- Animaciones fluidas (float, glow, shimmer, fadeInUp)
- Glassmorphism y efectos de partículas
- Drag & drop para subir CVs
- Responsive design

---

## 🛠️ **TECNOLOGÍAS**

### **Frontend**
- **Angular 19** con TypeScript
- **Tailwind CSS** + CSS personalizado
- **Google Fonts** (Inter)
- **Animaciones CSS** avanzadas

### **Backend**
- **FastAPI** (Python 3.13)
- **OpenAI API** (GPT-3.5, GPT-4o, Embeddings)
- **Supabase** (PostgreSQL + pgvector + Storage)
- **PyPDF2** y **pdfplumber** para extracción de PDFs
- **Pillow** para procesamiento de imágenes

### **Base de Datos**
- **PostgreSQL** con extensión **pgvector**
- **Supabase Storage** para archivos PDF
- **Row Level Security (RLS)** configurado
- Prefijo `TalentMatcher_` en todas las tablas

---

## 📦 **REQUISITOS PREVIOS**

### **Software Necesario**
- **Python 3.13** (o 3.12+)
- **Node.js 18+** y **npm**
- **Angular CLI 19**
- **Git**
- Cuenta en **OpenAI** (API Key)
- Cuenta en **Supabase** (proyecto configurado)

### **Claves API Requeridas**
- **OpenAI API Key** (con acceso a GPT-3.5, GPT-4, Embeddings)
- **Supabase URL** y **Service Role Key**

---

## 🚀 **INSTALACIÓN RÁPIDA**

### **1. Clonar el Repositorio**
```bash
git clone <repository-url>
cd "IAGENTEK TALENT MATCHER"
```

### **2. Configurar Base de Datos (Supabase)**

Ejecutar scripts SQL en orden:

```sql
-- En Supabase SQL Editor:
1. backend/database/01_enable_pgvector.sql
2. backend/database/02_create_tables.sql
3. backend/database/03_create_functions.sql
4. backend/database/04_create_storage_bucket.sql
5. backend/database/05_storage_rls_policies.sql
6. backend/database/06_add_candidate_info_columns.sql
```

### **3. Backend (FastAPI)**

```bash
cd backend

# Crear entorno virtual
python -m venv venv
.\venv\Scripts\activate  # Windows
# source venv/bin/activate  # Mac/Linux

# Instalar dependencias
pip install -r requirements.txt

# Configurar variables de entorno
copy env.example.txt .env
# Editar .env con tus claves

# Iniciar servidor
python -m app.main
# Disponible en: http://localhost:8000
```

### **4. Frontend (Angular)**

```bash
cd frontend

# Instalar dependencias
npm install

# Iniciar servidor de desarrollo
npm start
# Disponible en: http://localhost:4200
```

---

## ⚙️ **CONFIGURACIÓN**

### **Variables de Entorno (Backend)**

Crear archivo `backend/.env`:

```env
# OpenAI
OPENAI_API_KEY=sk-proj-YOUR_OPENAI_API_KEY_HERE...tu-api-key...

# Supabase
SUPABASE_URL=https://xxxxx.supabase.co
SUPABASE_KEY=eyJhbGc...tu-service-role-key...
STORAGE_BUCKET_NAME=TalentMatcher_cvs

# Configuración
ENVIRONMENT=development
```

### **Verificación de Configuración**

```bash
# Backend
cd backend
python -m app.main
# Debe iniciar sin errores en puerto 8000

# Frontend
cd frontend
npm start
# Debe abrir navegador en http://localhost:4200
```

---

## 📁 **ESTRUCTURA DEL PROYECTO**

```
IAGENTEK TALENT MATCHER/
├── backend/
│   ├── app/
│   │   ├── api/              # Endpoints FastAPI
│   │   ├── core/             # Configuración
│   │   ├── models/           # Pydantic schemas
│   │   └── services/         # Lógica de negocio
│   │       ├── openai_service.py      # GPT-3.5, GPT-4 Vision
│   │       ├── matching_service.py     # Lógica de matching
│   │       └── pdf_service.py         # Extracción PDF
│   ├── database/             # Scripts SQL
│   ├── requirements.txt
│   └── .env
│
├── frontend/
│   ├── src/
│   │   ├── app/
│   │   │   └── pages/match/  # Componente principal
│   │   ├── styles.css        # Estilos globales
│   │   └── index.html
│   ├── package.json
│   └── tailwind.config.js
│
└── Documentación/
    ├── README_PROYECTO.md             # Este archivo
    ├── GUIA_DEFINITIVA_PASO_A_PASO.md # Guía detallada
    ├── EMPIEZA_AQUI_AHORA.txt         # Quick start
    ├── PASOS_FINALES_DEFINITIVOS.md   # Setup completo
    ├── CREDENCIALES.md                # Template de credenciales
    ├── DESPLIEGUE.md                  # Guía de deployment
    └── INDICE_DOCUMENTACION.md        # Índice completo
```

---

## 📚 **DOCUMENTACIÓN TÉCNICA**

### **Guías de Configuración**
- **`EMPIEZA_AQUI_AHORA.txt`**: Inicio rápido en 5 pasos
- **`GUIA_DEFINITIVA_PASO_A_PASO.md`**: Setup completo con capturas
- **`PASOS_FINALES_DEFINITIVOS.md`**: Configuración definitiva
- **`CREDENCIALES.md`**: Template de credenciales

### **Documentación de Features**
- **`MATCHING_HUMANO_Y_FLEXIBLE.md`**: Sistema de matching con crédito parcial
- **`SISTEMA_VERSATIL_CUALQUIER_INDUSTRIA.md`**: Versatilidad multi-industria
- **`ANALISIS_VISUAL_CON_GPT4_VISION.md`**: Análisis de imágenes
- **`MEJORAS_ANALISIS_Y_PERFIL_CANDIDATO.md`**: Perfil completo del candidato

### **Documentación de Deployment**
- **`DESPLIEGUE.md`**: Guía de deploy en Railway/Netlify
- **`backend/README.md`**: Documentación del backend
- **`backend/INICIO_RAPIDO.md`**: Quick start del backend

### **Otros Documentos**
- **`INDICE_DOCUMENTACION.md`**: Índice completo de docs
- **`REDISEÑO_COMPLETO_2025.md`**: Especificaciones de diseño
- **`VER_DISEÑO_AHORA.txt`**: Guía visual del diseño

---

## 🚢 **DESPLIEGUE**

### **Backend (Railway)**
1. Crear proyecto en [Railway](https://railway.app)
2. Conectar repositorio
3. Configurar variables de entorno
4. Deploy automático

### **Frontend (Netlify)**
1. Build: `ng build --configuration production`
2. Subir carpeta `dist/frontend/browser/` a Netlify
3. Configurar redirects para SPA

Ver **`DESPLIEGUE.md`** para instrucciones detalladas.

---

## 🎯 **USO**

1. **Abrir aplicación**: http://localhost:4200
2. **Subir CV** (PDF) con drag & drop o selector
3. **Pegar descripción de vacante** en el textarea
4. **Calcular Afinidad** y ver resultados:
   - Score de compatibilidad general
   - Análisis detallado (Contexto IA, Habilidades, Experiencia)
   - Recomendaciones personalizadas de IA
   - Perfil completo del candidato

---

## 🤝 **CONTRIBUIR**

Este proyecto fue desarrollado por **Samael Hernández** para IAgentek.

---

## 📄 **LICENCIA**

Todos los derechos reservados © 2025 IAgentek

---

## 🆘 **SOPORTE**

Para dudas o problemas:
1. Consulta **`INDICE_DOCUMENTACION.md`** para encontrar la guía adecuada
2. Revisa **`GUIA_DEFINITIVA_PASO_A_PASO.md`** para setup completo
3. Verifica logs en backend (PowerShell) para debugging

---

## ✅ **CHECKLIST DE VERIFICACIÓN**

- [ ] Base de datos configurada (6 scripts SQL ejecutados)
- [ ] Backend corriendo sin errores (puerto 8000)
- [ ] Frontend corriendo sin errores (puerto 4200)
- [ ] OpenAI API Key válida y configurada
- [ ] Supabase URL y Service Role Key configuradas
- [ ] Storage bucket `TalentMatcher_cvs` creado
- [ ] RLS policies configuradas
- [ ] Prueba de matching exitosa (CV + Vacante)

---

**¡Listo para usar!** 🚀

