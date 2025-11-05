# Forest Design System v1.0

> **Instrucciones para Claude**: Este archivo define el sistema de diseno "Forest" creado por el Equipo 1073F.
> Al aplicar estos estilos a cualquier proyecto, LEE TODOS los archivos de esta carpeta y sigue las reglas exactamente.

## Regla Principal

**Light mode ONLY.** Nunca agregar dark mode del sistema operativo/navegador, `@custom-variant dark`, `prefers-color-scheme: dark`, ni `:host-context(.dark)`.

> **Nota:** El archivo `forest-dark-surface.css` NO es dark mode. Contiene variantes para componentes
> que se colocan sobre fondos oscuros (hero sections, gradient cards, sidebars oscuros) dentro del
> sistema light-mode. Usar la clase `.dark-surface` o los modificadores `--on-dark` es valido.

## Estructura de la Libreria

```
forest-design-system/
├── CLAUDE.md              ← Este archivo (instrucciones para Claude)
├── README.md              ← Documentacion de uso
├── package.json           ← Metadatos del paquete (@forest-ds/core)
├── .postcssrc.json        ← Config PostCSS para Tailwind v4
├── .gitignore
├── styles.css             ← Bundle completo legacy (copiar directo)
├── index.html             ← Preview visual + snippet de fonts
├── css/                   ← LIBRERIA CSS MODULAR
│   ├── forest.css         ← Entry point (importa todo)
│   ├── forest-theme.css   ← @theme overrides + tokens + base
│   ├── forest-components.css ← Clases de componentes (.btn, .card, .input, etc.)
│   ├── forest-utilities.css  ← Utilidades (glass, gradients, shadows)
│   ├── forest-animations.css ← Keyframes + animate-* + stagger
│   ├── forest-print.css   ← Estilos de impresion
│   └── forest-dark-surface.css ← Variantes para fondos oscuros (NO es dark mode)
└── docs/                  ← DOCUMENTACION POR COMPONENTE
    ├── 00-foundation.md   ← Paleta, tipografia, tokens
    ├── 01-buttons.md      ← Tipos de botones
    ├── 02-cards.md        ← Cards, glassmorphism
    ├── 03-forms.md        ← Inputs, selects, search
    ├── 04-navigation.md   ← Navbar, sidebar, links
    ├── 05-feedback.md     ← Toasts, loading, badges
    ├── 06-tables.md       ← Tablas, paginacion
    ├── 07-layout.md       ← Grid, spacing, responsive
    ├── 08-animations.md   ← Keyframes, transiciones
    └── 09-print.md        ← Print styles
```

## Dos formas de usar

### Opcion A: Bundle completo (rapido)
Copia `styles.css` directo a tu proyecto. Incluye todo en un archivo.

### Opcion B: Libreria modular (recomendado)
```css
@import "tailwindcss";
@import "./css/forest.css";        /* Todo junto */

/* O cherry-pick: */
@import "./css/forest-theme.css";
@import "./css/forest-components.css";
```

## Clases de Componentes Disponibles

### Botones
- `.btn` — Base (requerido)
- `.btn-primary` — Fondo forest, texto blanco
- `.btn-secondary` — Borde gris, fondo blanco
- `.btn-ghost` — Borde gris, transparente, pequeno
- `.btn-danger` — Rojo para acciones destructivas
- `.btn-icon` — Solo icono, 32x32
- `.btn-cta` — Grande, con sombra, hover lift

### Cards
- `.card` — Base con shadow-soft y hover elevacion
- `.card-compact` — Padding reducido
- `.card-section` — Contenedor de seccion (rounded-2xl)
- `.card-stat` — KPI con `.card-stat__label`, `.card-stat__value`, `.card-stat__desc`
- `.card-hero` — Fondo gradiente oscuro con `.card-hero__title`, `.card-hero__desc`
- `.card-feature` — Con icono `.card-feature__icon` que cambia en hover

### Formularios
- `.input` — Input de texto base
- `.input-compact` — Padding reducido
- `.input--error` — Estado error (borde rojo)
- `.label` — Label de campo
- `.select` — Select dropdown
- `.textarea` — Area de texto

### Tablas
- `.table-wrapper` — Contenedor con overflow y borde
- `.table` — Tabla base
- `.table--compact` — Padding reducido
- `.table td.mono` — Celda con font monospace

### Badges
- `.badge` — Base
- `.badge-active` — Verde con dot
- `.badge-inactive` — Gris
- `.badge-error` / `.badge-warning` / `.badge-info` — Semanticos
- `.tag` — Chip tecnico (monospace)
- `.tag-counter` — Con `.tag-counter__label` y `.tag-counter__count`

### Navegacion
- `.navbar` — Barra superior glassmorphism
- `.sidebar` — Panel lateral fijo
- `.sidebar-link` — Link con hover translateX, `.active` para activo
- `.sidebar-link__icon` — Icono del link
- `.breadcrumb` — Breadcrumbs con `.breadcrumb__current`

### Feedback
- `.toast` — Base toast
- `.toast-success` / `.toast-error` / `.toast-warning` / `.toast-info`
- `.loading-dots` — Tres `<span>` que pulsan
- `.skeleton` — Shimmer placeholder
- `.empty-state` — Con `.empty-state__icon`, `__title`, `__desc`

### Alerts (banners persistentes)
- `.alert` — Base con `.alert__icon`, `.alert__content`, `.alert__title`, `.alert__dismiss`
- `.alert-success` / `.alert-error` / `.alert-warning` / `.alert-info`

### Tabs
- `.tabs` — Contenedor de pestanas (border-bottom)
- `.tab` — Pestana individual, `.active` para activa
- `.tab-panel` — Panel de contenido

### Progress Bar
- `.progress` — Barra contenedora
- `.progress__bar` — Barra de progreso (ancho via `style="width: 60%"`)
- `.progress--success` / `.progress--warning` / `.progress--error` — Variantes de color
- `.progress--indeterminate` — Animacion continua
- `.progress--sm` / `.progress--lg` — Tamanos
- `.progress-labeled` — Con `.progress-labeled__value` para porcentaje

### Paginacion
- `.pagination` — Contenedor
- `.pagination__btn` — Boton, `.active` para pagina actual

### Utilidades
- `.glass` / `.glass-strong` / `.glass-subtle` — Glassmorphism
- `.gradient-primary` / `.gradient-accent` / `.gradient-hero` / `.gradient-dark`
- `.gradient-text` — Texto con gradiente
- `.shadow-soft` / `.shadow-forest` / `.shadow-forest-lg`
- `.divider` / `.divider-subtle`
- `.overlay` — Fondo oscuro para modales/sidebar mobile
- `.focus-ring` — Anillo de focus accesible
- `.no-print` — Ocultar al imprimir

### Variantes para Fondos Oscuros (dark-surface)
- `.dark-surface` — Clase contenedora: adapta hijos automaticamente
- `.btn-primary--on-dark` / `.btn-secondary--on-dark` / `.btn-ghost--on-dark`
- `.input--on-dark` / `.label--on-dark`
- `.badge--on-dark` / `.tag--on-dark`
- `.card--on-dark` — Glass effect sobre fondo oscuro
- `.divider--on-dark` / `.link--on-dark`

### Animaciones
- `.animate-fadeIn` / `.animate-fadeInUp` / `.animate-scaleIn`
- `.animate-slideUp` / `.animate-slideInLeft` / `.animate-slideInRight`
- `.animate-slideOutRight` / `.animate-spin`
- `.stagger-children` — Delays escalonados (60ms entre hijos, hasta 20)
- `.hover-lift` / `.hover-scale` / `.hover-glow` — Presets de hover
- `.transition-fast` / `.transition-normal` / `.transition-slow` / `.transition-spring`

## Como Aplicar a un Proyecto Nuevo

1. Copia la carpeta `css/` al proyecto
2. Agrega los `<link>` de fonts (ver `index.html`)
3. En tu CSS principal:
   ```css
   @import "tailwindcss";
   @import "./css/forest.css";
   ```
4. Usa las clases de Tailwind + las clases Forest juntas
5. Consulta `docs/*.md` para patrones HTML de cada componente
6. **Nunca** usar dark mode
7. **Nunca** usar fuentes menores a 12px
8. **Siempre** usar SVG inline para iconos

## Colores Tailwind Disponibles

Con el theme override, puedes usar directamente:
- `bg-forest`, `text-forest` → #04202C
- `bg-evergreen`, `text-evergreen` → #304040
- `bg-pine`, `text-pine` → #5B7065
- `bg-fog`, `text-fog` → #C9D1C8
- `bg-moss`, `text-moss` → #9EADA3
- `bg-bark`, `text-bark` → #1A3036
- `bg-midnight`, `text-midnight` → #021519
- Todos los `gray-*` / `slate-*` / `violet-*` ya estan remapeados a tonos forest

## Stack Compatible

- Tailwind CSS v4+ (con `@theme` overrides)
- Angular 19+ (standalone components)
- React / Next.js
- Vue / Nuxt
- HTML estatico
- Cualquier framework que soporte Tailwind CSS
