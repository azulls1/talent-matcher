# IAgentek Talent Matcher — Frontend (Angular 19)

## 🎯 Propósito

Interfaz de usuario profesional para analizar la afinidad entre CVs y descripciones de vacantes (JD) mediante Inteligencia Artificial. El frontend consume el backend FastAPI que proporciona análisis de embeddings y métricas de coincidencia.

## 📋 Características

- **Framework**: Angular 19 standalone (sin módulos, arquitectura moderna)
- **Estilos**: Tailwind CSS v3 + Bootstrap 5.3 (apoyo visual)
- **Calidad**: ESLint, Prettier (con plugin Tailwind), Husky, lint-staged
- **Arquitectura**: Componentes standalone, servicios inyectables, HttpClient
- **Branding**: Paleta corporativa IAgentek con soporte de modo oscuro

## 🚀 Requisitos

- **Node.js**: >= 20.x (recomendado 22.14.0)
- **npm**: >= 10.x (recomendado 10.9.2)
- **Angular CLI**: 19.2.5

## 📦 Instalación

```bash
# 1. Instalar dependencias
npm install

# 2. Configurar URL del backend
# Editar src/environments/environment.ts y environment.prod.ts
# Cambiar BACKEND_URL según tu entorno
```

## 🛠️ Desarrollo

```bash
# Servidor de desarrollo (http://localhost:4300)
npm run start

# Formatear código con Prettier
npm run format

# Ejecutar linter
npm run lint

# Validación completa (lint + build)
npm run check
```

## 🏗️ Build para Producción

```bash
# Compilar para producción
npm run build

# Los archivos se generarán en: dist/frontend/browser
# Listos para desplegar en Netlify, Vercel, Nginx, etc.
```

## 🎨 Branding IAgentek

### Paleta de Colores

- **Primary (Azul Corporativo)**: `#004AAD`
- **Accent (Dorado)**: `#FFD500`
- **Background Claro**: `#F9FAFB`
- **Background Oscuro**: `#0F172A`
- **Fuente**: Inter (Google Fonts)

### Dark Mode

El proyecto incluye un toggle de tema (claro/oscuro) que aplica la clase `.dark` al elemento raíz. Tailwind CSS maneja automáticamente los estilos del modo oscuro.

## 📂 Estructura del Proyecto

```
frontend/
├── src/
│   ├── app/
│   │   ├── pages/
│   │   │   └── match/          # Página principal de análisis
│   │   ├── services/
│   │   │   └── api.service.ts  # Servicio para consumir backend
│   │   ├── app.routes.ts       # Configuración de rutas
│   │   └── app.config.ts       # Configuración global (HttpClient)
│   ├── environments/
│   │   ├── environment.ts      # Variables de desarrollo
│   │   └── environment.prod.ts # Variables de producción
│   └── styles.css              # Estilos globales + Tailwind
├── tailwind.config.js          # Configuración de Tailwind
├── postcss.config.js           # PostCSS para Tailwind
└── angular.json                # Configuración de Angular CLI
```

## 🔌 Integración con Backend

El servicio `ApiService` consume dos endpoints principales:

### GET /health

Verifica que el backend FastAPI esté operativo.

### POST /match

Envía los datos del CV y la vacante para obtener el análisis de afinidad.

**Request (multipart/form-data)**:

- `cv_file`: Archivo PDF (opcional)
- `cv_text`: Texto del CV (alternativa al archivo)
- `vacante_text`: Descripción de la vacante (requerido)

**Response**:

```json
{
  "score_final": 0.85,
  "items": [
    { "metodo": "cosine_similarity", "score": 0.89 },
    { "metodo": "keywords_overlap", "score": 0.81 }
  ],
  "recomendaciones": ["Agregar experiencia en Python", "Certificación en AWS"]
}
```

## 🔐 Calidad del Código

### Pre-commit Hooks

Husky ejecuta automáticamente `lint-staged` antes de cada commit, formateando los archivos modificados con Prettier.

### Scripts de Calidad

```bash
# Formatear todo el proyecto
npm run format

# Ejecutar ESLint
npm run lint

# Validación completa (lint + build)
npm run check
```

## 🚀 Despliegue

### Netlify / Vercel

1. Conectar repositorio
2. Configurar:
   - **Build Command**: `npm run build`
   - **Publish Directory**: `dist/frontend/browser`
3. Agregar variable de entorno `BACKEND_URL` apuntando al backend

### Nginx

```nginx
server {
    listen 80;
    server_name talentmatcher.iagentek.com.mx;
    root /var/www/frontend/dist/frontend/browser;
    index index.html;

    location / {
        try_files $uri $uri/ /index.html;
    }
}
```

## 🔮 Roadmap

### Fase 2 (Futuro)

- [ ] **Angular Universal (SSR)**: Mejorar SEO y TTFB
- [ ] **i18n**: Internacionalización (español MX, inglés US)
- [ ] **Autenticación**: JWT + roles (admin, recruiter, candidate)
- [ ] **PWA**: Funcionalidad offline y notificaciones push

### Fase 3 (Futuro)

- [ ] **Dashboard Admin**: Métricas, histórico, gestión de vacantes
- [ ] **Filtros Avanzados**: Búsqueda por skills, experiencia, ubicación
- [ ] **Gráficas**: Visualización de datos con Chart.js o D3.js
- [ ] **Exportación**: PDF, Excel de resultados

## 📝 Notas Técnicas

- **Tailwind** es el sistema de estilos principal
- **Bootstrap** solo se usa para componentes específicos (grid, utilidades)
- Proyecto configurado en **modo estricto** de TypeScript
- Sin SSR por defecto (puede agregarse después con Angular Universal)

## 🤝 Contribución

1. Fork del proyecto
2. Crear rama: `git checkout -b feature/nueva-funcionalidad`
3. Commit: `git commit -m 'feat: agregar nueva funcionalidad'`
4. Push: `git push origin feature/nueva-funcionalidad`
5. Pull Request

## 📄 Licencia

Propietario: **IAgentek**. Todos los derechos reservados.

---

**Desarrollado con ❤️ por el equipo IAgentek**
