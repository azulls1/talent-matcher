# 12 — Accessibility: A11y Guidelines

## Contrast Ratios

Forest palette verification (WCAG AA 4.5:1 minimum):

| Combinacion | Ratio | Status |
|-------------|-------|--------|
| `#04202C` on `#F7F8F7` (forest on gray-50) | **15.2:1** | AAA |
| `#04202C` on `#FFFFFF` (forest on white) | **16.3:1** | AAA |
| `#304040` on `#F7F8F7` (evergreen on gray-50) | **8.9:1** | AAA |
| `#5B7065` on `#F7F8F7` (pine on gray-50) | **4.6:1** | AA |
| `#7D8F84` on `#F7F8F7` (gray-500 on gray-50) | **3.4:1** | AA Large |
| `#FFFFFF` on `#04202C` (white on forest) | **16.3:1** | AAA |
| `#C9D1C8` on `#04202C` (fog on forest) | **10.1:1** | AAA |

### Regla de contraste

- **Texto body**: usar `text-gray-900` (#04202C) o `text-gray-700` (#304040) minimo
- **Texto secundario**: `text-gray-500` (#7D8F84) solo en tamano `text-sm` o mayor
- **Labels/captions**: `text-gray-600` (#5B7065) es el mas claro permitido
- **Nunca** usar `text-gray-400` (#9EADA3) para texto informativo — solo para placeholders y decorativo

---

## Focus Management

### Focus Ring

Todos los elementos interactivos DEBEN tener un focus ring visible:

```css
/* Ya incluido en forest-utilities.css */
.focus-ring:focus-visible {
  outline: none;
  box-shadow: 0 0 0 2px white, 0 0 0 4px #04202C;
}
```

### Focus por tipo de elemento

| Elemento | Focus Style |
|----------|-------------|
| Buttons | `focus:ring-2 focus:ring-[#04202C]` |
| Inputs | `focus:ring-2 focus:ring-[#04202C] focus:border-transparent` |
| Links | `focus-visible:ring-2 focus-visible:ring-[#04202C] focus-visible:ring-offset-2` |
| Cards interactivas | `focus-visible:ring-2 focus-visible:ring-[#04202C]` |

### Siempre usar `focus-visible` (no `focus`)

```html
<!-- Correcto: solo muestra ring con teclado -->
<button class="btn btn-primary focus-visible:ring-2 focus-visible:ring-[#04202C]">

<!-- Incorrecto: muestra ring al hacer click tambien -->
<button class="btn btn-primary focus:ring-2">
```

---

## ARIA Attributes

### Botones con solo icono

```html
<!-- Siempre agregar aria-label -->
<button class="btn btn-icon" aria-label="Cerrar">
  <svg class="w-4 h-4" aria-hidden="true">...</svg>
</button>
```

### Modales

```html
<div role="dialog" aria-modal="true" aria-labelledby="modal-title" aria-describedby="modal-desc">
  <h2 id="modal-title">Titulo del Modal</h2>
  <p id="modal-desc">Descripcion del contenido.</p>
  <!-- contenido -->
</div>
```

**Focus trap obligatorio**: Al abrir un modal, el foco debe quedar atrapado dentro.
Tab solo cicla entre elementos interactivos del modal. Escape lo cierra.
Al cerrar, devolver el foco al elemento que lo abrio.
Ver `docs/10-modals.md` para la implementacion JS del focus trap.

### Navegacion

```html
<nav aria-label="Menu principal">
  <a href="/" aria-current="page" class="sidebar-link active">Dashboard</a>
  <a href="/settings" class="sidebar-link">Configuracion</a>
</nav>
```

### Tablas

```html
<table class="table" role="table">
  <thead>
    <tr>
      <th scope="col">Columna</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Dato</td>
    </tr>
  </tbody>
</table>
```

### Loading states

```html
<div class="loading-dots" role="status" aria-label="Cargando">
  <span></span><span></span><span></span>
</div>

<div aria-live="polite" aria-busy="true">
  <!-- Contenido que esta cargando -->
</div>
```

### Toasts

```html
<div class="toast toast-success" role="alert" aria-live="polite">
  Operacion exitosa
</div>

<div class="toast toast-error" role="alert" aria-live="assertive">
  Error al procesar
</div>
```

---

## Keyboard Navigation

### Tab Order

| Patron | Comportamiento |
|--------|----------------|
| Pagina normal | Tab sigue el DOM order natural |
| Modal abierto | Focus trap — Tab cicla solo dentro del modal (ver `10-modals.md`) |
| Dropdown abierto | Arrow keys navegan opciones, Escape cierra |
| Sidebar | Tab navega links, Enter activa |

### Atajos de teclado

```html
<!-- Escape para cerrar -->
<div role="dialog" @keydown.escape="close()">

<!-- Enter/Space para activar -->
<button @keydown.enter="action()" @keydown.space="action()">
```

---

## Motion & Animation

### Respetar prefers-reduced-motion

```css
@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}
```

**Agregar este bloque al final de `forest-animations.css`.**

---

## Semantic HTML Checklist

| Elemento | HTML Correcto | HTML Incorrecto |
|----------|---------------|-----------------|
| Navegacion | `<nav>` | `<div class="nav">` |
| Header | `<header>` | `<div class="header">` |
| Sidebar | `<aside>` | `<div class="sidebar">` |
| Contenido | `<main>` | `<div class="main">` |
| Seccion | `<section>` | `<div class="section">` |
| Footer | `<footer>` | `<div class="footer">` |
| Lista | `<ul>/<ol>` | `<div>` con items |
| Headings | `<h1>-<h6>` en orden | `<div class="title">` |

---

## Image Alt Text

```html
<!-- Decorativo (no informativo) -->
<svg aria-hidden="true" class="w-4 h-4">...</svg>

<!-- Informativo -->
<img alt="Grafico de barras mostrando incremento de 12% en procesamiento" src="chart.png">

<!-- Sin alt = error de accesibilidad -->
<img src="icon.png">  <!-- MAL -->
```

---

## Reglas de Accesibilidad

1. **Contraste minimo**: AA (4.5:1) para texto normal, AA (3:1) para texto grande
2. **Focus visible**: Todos los elementos interactivos DEBEN tener focus ring
3. **aria-label**: Obligatorio en botones sin texto (icon buttons)
4. **Headings**: Siempre en orden jerarquico (h1 > h2 > h3), nunca saltar niveles
5. **Semantic HTML**: Usar `<nav>`, `<main>`, `<section>`, `<header>`, `<footer>`
6. **Reduced motion**: Respetar `prefers-reduced-motion`
7. **Role + aria-live**: En toasts y loading states
8. **SVG icons**: Siempre `aria-hidden="true"` si son decorativos
9. **Skip link**: Considerar agregar "Skip to main content" para keyboard users
