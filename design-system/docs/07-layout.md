# 07 — Layout: Grid, Spacing, Responsive, Containers

## Page Container

```html
<main class="flex-1 p-4 sm:p-6 lg:p-8">
  <div class="max-w-7xl mx-auto">
    <!-- contenido -->
  </div>
</main>
```

---

## Page Title Section

```html
<div class="mb-6 sm:mb-8">
  <h1 class="text-xl sm:text-2xl font-bold text-gray-900 font-display">Titulo de Pagina</h1>
  <p class="text-sm text-gray-500 mt-1">Descripcion breve de la seccion</p>
</div>
```

---

## App Shell (sidebar + content)

```html
<div class="min-h-screen bg-gray-50 flex">
  <!-- Sidebar (240px fixed en desktop, hidden en mobile) -->
  <aside class="sidebar hidden lg:block">
    <!-- nav links -->
  </aside>

  <!-- Main content -->
  <div class="flex-1 lg:ml-[240px] flex flex-col">
    <!-- Navbar -->
    <header class="navbar px-4 lg:px-6">
      <div class="flex items-center justify-between h-14">
        <!-- ... -->
      </div>
    </header>

    <!-- Page content -->
    <main class="flex-1 p-4 sm:p-6 lg:p-8">
      <div class="max-w-7xl mx-auto">
        <!-- contenido -->
      </div>
    </main>

    <!-- Footer -->
    <footer class="border-t border-gray-200 py-4 px-6 text-center text-xs text-gray-500">
      <p>Proyecto de <span class="font-medium text-gray-700">Equipo</span> &mdash; 2026</p>
    </footer>
  </div>
</div>
```

---

## Grid: Stats / KPIs

```html
<div class="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-4 gap-4">
  <!-- Stat cards -->
  <div class="p-5 rounded-xl bg-white border border-gray-100 shadow-md">...</div>
  <div class="p-5 rounded-xl bg-white border border-gray-100 shadow-md">...</div>
  <div class="p-5 rounded-xl bg-white border border-gray-100 shadow-md">...</div>
  <div class="p-5 rounded-xl bg-white border border-gray-100 shadow-md">...</div>
</div>
```

---

## Grid: Feature Cards

```html
<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-5">
  <!-- Feature cards -->
</div>
```

---

## Grid: Two Column (content + sidebar)

```html
<div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
  <!-- Contenido principal (2/3) -->
  <div class="lg:col-span-2">
    <!-- seccion card -->
  </div>

  <!-- Sidebar (1/3) -->
  <div class="space-y-4">
    <!-- cards auxiliares -->
  </div>
</div>
```

---

## Spacing Scale

| Token | Tailwind | Pixels | Uso |
|-------|----------|--------|-----|
| `gap-1.5` | 6px | Separacion minima (badges, dots) |
| `gap-2` | 8px | Entre elementos inline |
| `gap-3` | 12px | Entre items de lista |
| `gap-4` | 16px | Gap de grid compacto |
| `gap-5` | 20px | Gap de grid estandar |
| `gap-6` | 24px | Gap de grid amplio |
| `mb-4` | 16px | Margen entre secciones compactas |
| `mb-6` | 24px | Margen entre secciones |
| `mb-8` | 32px | Margen entre secciones amplias |
| `p-4` | 16px | Padding mobile |
| `p-5` | 20px | Padding card compacta |
| `p-6` | 24px | Padding card estandar |
| `p-6 sm:p-10` | 24-40px | Padding seccion grande |

---

## Responsive Breakpoints

| Breakpoint | Tailwind | CSS Token | Uso |
|------------|----------|-----------|-----|
| Default | `<640px` | — | Mobile: 1 columna, `p-4` |
| `sm:` | `>=640px` | `--bp-sm: 640px` | Tablet: 2 columnas, `p-6` |
| `md:` | `>=768px` | `--bp-md: 768px` | Tablet landscape |
| `lg:` | `>=1024px` | `--bp-lg: 1024px` | Desktop: sidebar visible, `p-8` |
| `xl:` | `>=1280px` | `--bp-xl: 1280px` | Wide: contenido centrado `max-w-7xl` |

> **Nota**: Los tokens `--bp-*` estan definidos en `:root` como referencia.
> CSS media queries no soportan `var()`, asi que los valores se usan directamente en `@media`.

---

## Stack Vertical (space-y)

```html
<div class="space-y-4">
  <div>Seccion 1</div>
  <div>Seccion 2</div>
  <div>Seccion 3</div>
</div>
```

---

## Section Divider

```html
<hr class="border-gray-200 my-6">
```

### Divider con Texto

```html
<div class="flex items-center gap-3 my-6">
  <div class="flex-1 h-px bg-gray-200"></div>
  <span class="text-xs text-gray-500 font-medium">o</span>
  <div class="flex-1 h-px bg-gray-200"></div>
</div>
```

---

## Scroll Container (horizontal)

```html
<div class="overflow-x-auto -mx-4 px-4 sm:-mx-6 sm:px-6">
  <div class="flex gap-3 min-w-max">
    <!-- items horizontales -->
  </div>
</div>
```

---

## Reglas

1. Background de pagina: siempre `bg-gray-50`, nunca blanco puro
2. Contenido maximo: `max-w-7xl mx-auto`
3. Sidebar: `240px` fixed, oculto en mobile (`hidden lg:block`)
4. Padding responsive: `p-4 sm:p-6 lg:p-8`
5. Grid gaps: `gap-4` para compacto, `gap-5` para estandar, `gap-6` para amplio
6. Stacks verticales: usar `space-y-4` o `space-y-6`
7. Nunca usar `100vw` para evitar overflow por scrollbar
