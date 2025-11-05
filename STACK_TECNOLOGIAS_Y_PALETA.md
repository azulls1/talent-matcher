# 🚀 IAgentek Talent Matcher - Stack de Tecnologías y Paleta de Colores

## 📋 Stack de Tecnologías con Versiones

### 🤖 Inteligencia Artificial

| Tecnología | Versión | Uso |
|------------|---------|-----|
| **OpenAI API** | `1.54.0` | GPT-4o Vision, GPT-3.5-turbo, Text-Embedding-ada-002 |
| **RapidFuzz** | `3.10.0` | Fuzzy matching con Levenshtein distance |
| **TF-IDF** | Built-in Python | Análisis de importancia de términos |
| **pgvector** | `0.3.5` | Búsqueda semántica con vectores en PostgreSQL |

### ⚡ Backend

| Tecnología | Versión | Uso |
|------------|---------|-----|
| **Python** | `3.13` | Lenguaje principal del backend |
| **FastAPI** | `0.115.0` | Framework web asíncrono |
| **Uvicorn** | `0.32.0` | Servidor ASGI |
| **Pydantic** | `>=2.8.0,<2.10.0` | Validación de datos y configuración |
| **Pydantic Settings** | `>=2.4.0,<2.7.0` | Gestión de variables de entorno |
| **python-dotenv** | `1.0.1` | Carga de variables de entorno |
| **httpx** | `0.27.2` | Cliente HTTP asíncrono |
| **python-multipart** | `0.0.12` | Manejo de archivos multipart |

### 🗄️ Base de Datos

| Tecnología | Versión | Uso |
|------------|---------|-----|
| **Supabase** | `2.9.1` | Cliente de Supabase (PostgreSQL) |
| **PostgreSQL** | (Supabase) | Base de datos principal |
| **psycopg2-binary** | `>=2.9.9` | Driver de PostgreSQL |
| **pgvector** | `0.3.5` | Extensión para búsqueda vectorial |

### 📄 Procesamiento de Documentos

| Tecnología | Versión | Uso |
|------------|---------|-----|
| **PyPDF2** | `3.0.1` | Extracción de texto de PDFs |
| **pdfplumber** | `0.11.4` | Análisis avanzado de PDFs |
| **Pillow** | `11.0.0` | Procesamiento de imágenes extraídas de PDFs |

### 🌐 Web Scraping y Enrichment

| Tecnología | Versión | Uso |
|------------|---------|-----|
| **BeautifulSoup4** | `4.12.2` | Parsing de HTML |
| **aiohttp** | `>=3.11.14,<4.0.0` | Requests asíncronos (compatible con Supabase realtime) |

### 🎨 Frontend

| Tecnología | Versión | Uso |
|------------|---------|-----|
| **Angular** | `19.2.0` | Framework principal |
| **TypeScript** | `5.7.2` | Lenguaje de programación |
| **RxJS** | `7.8.0` | Programación reactiva |
| **Zone.js** | `0.15.0` | Detección de cambios |
| **Bootstrap** | `5.3.3` | Framework CSS |
| **Tailwind CSS** | `3.4.18` | Framework CSS utility-first |
| **Angular CLI** | `19.2.5` | Herramientas de desarrollo |

### 🛠️ Herramientas de Desarrollo

| Tecnología | Versión | Uso |
|------------|---------|-----|
| **Node.js** | (No requerido) | Solo para desarrollo local |
| **npm** | (Latest) | Gestor de paquetes |
| **ESLint** | `9.28.0` | Linter de código |
| **Prettier** | `3.6.2` | Formateador de código |
| **Husky** | `9.1.7` | Git hooks |
| **lint-staged** | `16.2.6` | Linting pre-commit |

### 🐳 Deployment

| Tecnología | Versión | Uso |
|------------|---------|-----|
| **Docker** | (Latest) | Contenedorización |
| **Docker Compose** | `3.7` | Orquestación de servicios |
| **Traefik** | (Latest) | Reverse proxy y load balancer |
| **Portainer** | (Latest) | Gestión de contenedores |

### 🔧 Utilidades

| Tecnología | Versión | Uso |
|------------|---------|-----|
| **typing-extensions** | `4.12.2` | Extensiones de tipos |
| **fastapi-cors** | `0.0.6` | Configuración CORS |

---

## 🎨 Paleta de Colores

### Colores Principales

#### Azul Navy (Fondo Principal)
```css
--navy-dark: #0a1128    /* Azul oscuro principal */
--navy-medium: #001f54   /* Azul medio */
--navy-light: #034078    /* Azul claro */
```

**Uso:**
- Fondo principal de la aplicación
- Headers y footers
- Cards con glassmorphism
- Gradientes de fondo

#### Dorado Gold (Acentos)
```css
--gold: #ffd700          /* Dorado principal */
--gold-light: #ffe44d    /* Dorado claro */
--gold-dark: #b8860b     /* Dorado oscuro */
```

**Uso:**
- Botones principales
- Títulos y textos destacados
- Bordes y acentos
- Efectos hover y animaciones
- Badges y etiquetas

#### Colores Secundarios
```css
--blue-glow: #1e90ff     /* Azul brillante para efectos */
--white: #ffffff          /* Blanco puro */
--gray-light: #e5e7eb     /* Gris claro para textos secundarios */
```

### Aplicación de la Paleta

#### Gradientes Principales
```css
/* Fondo de la aplicación */
background: linear-gradient(135deg, 
  var(--navy-dark) 0%, 
  var(--navy-medium) 50%, 
  var(--navy-light) 100%
);

/* Botones principales */
background: linear-gradient(135deg, var(--gold), var(--gold-dark));

/* Títulos con efecto shimmer */
background: linear-gradient(135deg, 
  var(--gold) 0%, 
  var(--gold-light) 50%, 
  var(--gold) 100%
);
```

#### Efectos Glassmorphism
```css
/* Cards con efecto de vidrio */
background: rgba(255, 255, 255, 0.05);
backdrop-filter: blur(10px);
border: 1px solid rgba(255, 255, 255, 0.1);
```

#### Estados y Hover
```css
/* Hover en botones */
border-color: var(--gold);
background: rgba(255, 215, 0, 0.1);
color: var(--gold);

/* Estados de éxito/error */
--success: #10b981  /* Verde para éxito */
--error: #ef4444    /* Rojo para errores */
```

### Esquema de Colores por Componente

#### Header
- **Fondo:** `rgba(10, 17, 40, 0.95)` (navy-dark con transparencia)
- **Borde:** `rgba(255, 215, 0, 0.2)` (gold con transparencia)
- **Logo:** Gradiente gold a gold-light
- **Links:** `var(--gray-light)` → `var(--gold)` en hover

#### Botones
- **Primario:** Gradiente `gold` a `gold-dark`
- **Secundario:** `rgba(255, 255, 255, 0.1)` con borde
- **Hover:** Transformación y sombra dorada

#### Cards
- **Fondo:** `rgba(255, 255, 255, 0.05)` con blur
- **Borde:** `rgba(255, 255, 255, 0.1)`
- **Hover:** Borde dorado y elevación

#### Footer
- **Fondo:** `rgba(10, 17, 40, 0.95)`
- **Títulos:** Gradiente gold
- **Texto:** `var(--gray-light)`
- **Links:** `var(--gray-light)` → `var(--gold)` en hover

#### Resultados
- **Score Display:** Gradiente con gold y blue-glow
- **Análisis Items:** Borde izquierdo dorado
- **Recomendaciones:** Fondo semitransparente con borde dorado

---

## 📐 Especificaciones de Diseño

### Tipografía
- **Familia:** 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif
- **Tamaños:**
  - Títulos principales: `2.5rem` (40px)
  - Subtítulos: `1.2rem` (19.2px)
  - Texto normal: `1rem` (16px)
  - Texto pequeño: `0.85rem` (13.6px)

### Espaciado
- **Padding de cards:** `2rem` (32px)
- **Gap entre elementos:** `1.5rem` (24px)
- **Border radius:** `12px` - `20px`

### Sombras
```css
/* Sombra estándar */
box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);

/* Sombra dorada (hover) */
box-shadow: 0 12px 48px rgba(255, 215, 0, 0.2);

/* Sombra de botones */
box-shadow: 0 6px 20px rgba(255, 215, 0, 0.4);
```

### Animaciones
- **Float:** Movimiento suave vertical (3s)
- **Glow:** Efecto de brillo pulsante (1.5s)
- **Shimmer:** Efecto de brillo deslizante (3s)
- **FadeInUp:** Entrada desde abajo (0.8s)
- **Pulse-gold:** Pulso dorado (2s)

---

## 🎯 Resumen Ejecutivo

### Stack Tecnológico
- **Frontend:** Angular 19 + TypeScript 5.7 + Tailwind CSS 3.4
- **Backend:** Python 3.13 + FastAPI 0.115.0
- **Base de Datos:** Supabase (PostgreSQL + pgvector)
- **IA:** OpenAI API 1.54.0 (GPT-4o Vision, GPT-3.5-turbo, Embeddings)
- **Deployment:** Docker + Docker Swarm + Traefik + Portainer

### Paleta de Colores
- **Principal:** Azul Navy (#0a1128, #001f54, #034078)
- **Acento:** Dorado Gold (#ffd700, #ffe44d, #b8860b)
- **Secundarios:** Azul brillante (#1e90ff), Blanco (#ffffff), Gris claro (#e5e7eb)
- **Estilo:** Glassmorphism + Gradientes + Animaciones premium

### Características de Diseño
- ✅ Diseño responsive (mobile-first)
- ✅ Glassmorphism UI 2025
- ✅ Animaciones fluidas
- ✅ Dark theme premium
- ✅ Efectos de partículas
- ✅ Drag & Drop intuitivo

---

**Desarrollado por Samael Hernández**  
**© 2025 IAgentek. Todos los derechos reservados.**

