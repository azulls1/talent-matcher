# Forest Design System

Sistema de diseno inspirado en la naturaleza, construido sobre **Tailwind CSS v4**. Paleta de verdes bosque, glassmorphism, animaciones estilo Apple y clases de componentes listas para usar.

## Inicio Rapido

### 1. Instalar Tailwind CSS v4

```bash
npm install tailwindcss @tailwindcss/postcss
```

### 2. Agregar las fuentes en tu `<head>`

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@400;500;600;700&family=DM+Sans:ital,opsz,wght@0,9..40,400;0,9..40,500;0,9..40,600;0,9..40,700;1,9..40,400&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
```

### 3. Importar en tu CSS

**Bundle completo (todo incluido):**
```css
@import "tailwindcss";
@import "./css/forest.css";
```

**Importacion individual (tree-shake):**
```css
@import "tailwindcss";
@import "./css/forest-theme.css";       /* Colores, tokens, base */
@import "./css/forest-components.css";   /* Botones, cards, formularios, etc. */
@import "./css/forest-utilities.css";    /* Glass, gradientes, sombras */
@import "./css/forest-animations.css";   /* Keyframes + clases utilitarias */
@import "./css/forest-print.css";        /* Estilos de impresion */
```

### 4. Configuracion PostCSS

```json
{
  "plugins": {
    "@tailwindcss/postcss": {}
  }
}
```

## Paleta de Colores

| Nombre | Hex | Clase CSS |
|--------|-----|-----------|
| Forest | `#04202C` | `text-forest`, `bg-forest` |
| Evergreen | `#304040` | `text-evergreen`, `bg-evergreen` |
| Pine | `#5B7065` | `text-pine`, `bg-pine` |
| Fog | `#C9D1C8` | `text-fog`, `bg-fog` |
| Moss | `#9EADA3` | `text-moss`, `bg-moss` |

Todas las clases `gray-*`, `slate-*` y `violet-*` de Tailwind estan remapeadas a verdes con tinte bosque.

## Clases de Componentes

### Botones
```html
<button class="btn btn-primary">Primario</button>
<button class="btn btn-secondary">Secundario</button>
<button class="btn btn-ghost">Ghost</button>
<button class="btn btn-danger">Peligro</button>
<button class="btn btn-icon"><svg>...</svg></button>
<button class="btn btn-cta">Descargar</button>
```

### Cards
```html
<div class="card">Card estandar</div>
<div class="card-section">Contenedor de seccion</div>
<div class="card-stat">
  <div class="card-stat__label">Etiqueta</div>
  <div class="card-stat__value">1,234</div>
  <div class="card-stat__desc">Descripcion</div>
</div>
<div class="card-hero">
  <h1 class="card-hero__title">Hero</h1>
  <p class="card-hero__desc">Descripcion</p>
</div>
```

### Formularios
```html
<label class="label">Nombre</label>
<input class="input" placeholder="Escribe aqui...">
<input class="input input--error" placeholder="Estado de error">
<select class="select">...</select>
<textarea class="textarea"></textarea>
```

### Tablas
```html
<div class="table-wrapper">
  <table class="table">
    <thead><tr><th>Columna</th></tr></thead>
    <tbody><tr><td>Datos</td></tr></tbody>
  </table>
</div>
```

### Badges
```html
<span class="badge badge-active">Activo</span>
<span class="badge badge-error">Error</span>
<span class="tag">VMIP3S0</span>
```

### Navegacion
```html
<header class="navbar">...</header>
<aside class="sidebar">
  <a class="sidebar-link active">Dashboard</a>
  <a class="sidebar-link">Configuracion</a>
</aside>
```

### Alerts (banners persistentes)
```html
<div class="alert alert-success">
  <div class="alert__content">
    <div class="alert__title">Exito</div>
    Operacion completada correctamente.
  </div>
</div>
<div class="alert alert-error">...</div>
<div class="alert alert-warning">...</div>
<div class="alert alert-info">...</div>
```

### Tabs
```html
<div class="tabs">
  <button class="tab active">Pestaña 1</button>
  <button class="tab">Pestaña 2</button>
  <button class="tab">Pestaña 3</button>
</div>
<div class="tab-panel">Contenido de la pestaña</div>
```

### Barra de Progreso
```html
<div class="progress">
  <div class="progress__bar" style="width: 60%"></div>
</div>
<div class="progress progress--indeterminate">
  <div class="progress__bar"></div>
</div>
```

### Cargando
```html
<div class="loading-dots"><span></span><span></span><span></span></div>
<div class="skeleton" style="width:200px;height:16px;"></div>
```

### Toasts
```html
<div class="toast toast-success">Guardado!</div>
<div class="toast toast-error">Error</div>
```

## Clases Utilitarias

### Glassmorphism
```html
<div class="glass">Glass estandar</div>
<div class="glass-strong">Glass opaco</div>
<div class="glass-subtle">Glass ligero</div>
```

### Gradientes
```html
<div class="gradient-primary">Forest a Pine</div>
<div class="gradient-dark">Fondo hero</div>
<span class="gradient-text">Texto con gradiente</span>
```

### Sombras
```html
<div class="shadow-soft">Sombra neutra</div>
<div class="shadow-forest">Tinte forest</div>
<div class="shadow-forest-lg">Elevada</div>
```

### Animaciones
```html
<div class="animate-fadeIn">Aparece con fade</div>
<div class="animate-fadeInUp">Sube + fade</div>
<div class="animate-scaleIn">Escala al entrar</div>
<div class="animate-slideUp">Sube (16px)</div>
<div class="animate-slideInLeft">Desde la izquierda</div>
<div class="animate-slideInRight">Desde la derecha</div>
```

### Stagger (animacion escalonada)
```html
<div class="stagger-children">
  <div class="animate-fadeInUp">1ro (60ms)</div>
  <div class="animate-fadeInUp">2do (120ms)</div>
  <div class="animate-fadeInUp">3ro (180ms)</div>
  <!-- Soporta hasta 20 hijos -->
</div>
```

### Presets de Hover
```html
<div class="hover-lift">Se eleva al pasar el mouse</div>
<div class="hover-scale">Escala al pasar el mouse</div>
<div class="hover-glow">Brilla al pasar el mouse</div>
```

### Impresion
```html
<div class="no-print">Oculto al imprimir</div>
<section class="print-break-before">Pagina nueva</section>
<table class="print-avoid-break">No se divide</table>
```

## Tipografia

| Fuente | Rol | Clase |
|--------|-----|-------|
| Sora | Display / Titulos | `.font-display` |
| DM Sans | Cuerpo / UI | Por defecto en `body` |
| JetBrains Mono | Codigo / Tags | `.font-mono` |

## Reglas de Diseno

1. **Solo light mode** — Sin dark mode, nunca
2. **Forest primero** — `#04202C` es el color de accion principal
3. **Glassmorphism** — Usar `glass` / `glass-strong` para elementos flotantes
4. **Easing Apple** — `cubic-bezier(0.25, 0.1, 0.25, 1)` en todas las transiciones
5. **Fuente minima** — Nunca menor a 12px (`text-xs`)
6. **Iconos SVG** — Siempre SVG inline, nunca entidades HTML
7. **Fondo de pagina** — Siempre `bg-gray-50` (#F7F8F7), nunca blanco puro

## Documentacion

Patrones detallados para cada categoria de componente en la carpeta `docs/`:

| Archivo | Contenido |
|---------|-----------|
| `00-foundation.md` | Colores, tipografia, tokens |
| `01-buttons.md` | Todas las variantes de botones |
| `02-cards.md` | Cards, glass, secciones hero |
| `03-forms.md` | Inputs, selects, textareas |
| `04-navigation.md` | Navbar, sidebar, breadcrumbs |
| `05-feedback.md` | Toasts, carga, badges |
| `06-tables.md` | Tablas, paginacion |
| `07-layout.md` | Grid, espaciado, responsivo |
| `08-animations.md` | Keyframes, transiciones |
| `09-print.md` | Estilos de impresion |
| `10-modals.md` | Modales, dialogos, dropdowns |
| `11-patterns.md` | Patrones de paginas completas |
| `12-accessibility.md` | Guias de accesibilidad |

## Stack Compatible

- Tailwind CSS v4+ (con `@theme` overrides)
- Angular 19+ (standalone components)
- React / Next.js
- Vue / Nuxt
- HTML estatico
- Cualquier framework que soporte Tailwind CSS

## Licencia

MIT
