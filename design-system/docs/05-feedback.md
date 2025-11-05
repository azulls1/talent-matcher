# 05 — Feedback: Toasts, Loading, Badges

## Toast Notifications

Aparecen desde la esquina superior derecha con animacion slide-in.

### Success

```html
<div class="flex items-center gap-3 bg-green-50 border border-green-200 text-green-800 rounded-xl px-5 py-3.5 text-sm font-medium shadow-lg transition-all duration-300 ease-out">
  <svg class="w-5 h-5 flex-shrink-0 text-green-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"/>
  </svg>
  <span>Operacion exitosa</span>
</div>
```

### Error

```html
<div class="flex items-center gap-3 bg-red-50 border border-red-200 text-red-800 rounded-xl px-5 py-3.5 text-sm font-medium shadow-lg">
  <svg class="w-5 h-5 flex-shrink-0 text-red-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
  </svg>
  <span>Error al procesar</span>
</div>
```

### Animacion de entrada/salida

```
Entrada: opacity-0 translate-x-4  ->  opacity-100 translate-x-0
Salida:  opacity-100 translate-x-0  ->  opacity-0 translate-x-4
Duracion: 300ms ease-out
```

---

## Loading Spinner (dots)

Tres puntos que pulsan secuencialmente.

```html
<div class="flex items-center gap-1.5">
  <div class="w-2 h-2 rounded-full bg-[#04202C] animate-pulse" style="animation-delay: 0s"></div>
  <div class="w-2 h-2 rounded-full bg-[#04202C] animate-pulse" style="animation-delay: 0.16s"></div>
  <div class="w-2 h-2 rounded-full bg-[#04202C] animate-pulse" style="animation-delay: 0.32s"></div>
</div>
```

### Spinner SVG (circular)

```html
<svg class="w-8 h-8 animate-spin text-[#304040]" fill="none" viewBox="0 0 24 24">
  <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
  <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
</svg>
```

---

## Loading Banner (barra de progreso)

```html
<div class="rounded-xl overflow-hidden" style="background: linear-gradient(to right, #04202C, #304040, #04202C);">
  <div class="px-5 py-4 flex items-center gap-4">
    <div class="flex gap-1">
      <div class="w-2 h-2 rounded-full bg-white/80 animate-pulse"></div>
      <div class="w-2 h-2 rounded-full bg-white/80 animate-pulse" style="animation-delay:0.16s"></div>
      <div class="w-2 h-2 rounded-full bg-white/80 animate-pulse" style="animation-delay:0.32s"></div>
    </div>
    <span class="text-white/90 text-sm font-medium">Procesando...</span>
  </div>
  <!-- Progress bar -->
  <div class="h-0.5 bg-white/10">
    <div class="h-full bg-white/40 w-2/5" style="animation: indeterminate 1.5s ease-in-out infinite;"></div>
  </div>
</div>
```

---

## Skeleton / Placeholder

```html
<div class="animate-pulse space-y-3">
  <div class="h-4 bg-gray-200 rounded w-3/4"></div>
  <div class="h-4 bg-gray-200 rounded w-1/2"></div>
  <div class="h-4 bg-gray-200 rounded w-5/6"></div>
</div>
```

---

## Badges / Tags

### Status Badge

```html
<!-- Activo -->
<span class="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-xs font-medium bg-emerald-50 text-emerald-600">
  <span class="w-1.5 h-1.5 rounded-full bg-emerald-500"></span>
  Activo
</span>

<!-- Inactivo -->
<span class="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-xs font-medium bg-gray-50 text-gray-600">
  Inactivo
</span>
```

### Tag Chip (tecnico)

```html
<span class="inline-block px-2 py-0.5 rounded text-xs font-mono text-[#04202C] bg-white border border-gray-200">
  VMIP3S0
</span>
```

### Tag con Contador

```html
<div class="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full text-sm border border-[#04202C] bg-[#04202C]/10 text-[#04202C] hover:bg-[#04202C]/20 transition-colors">
  <span class="font-mono font-semibold">TAG</span>
  <span class="bg-[#04202C] text-white text-xs font-bold px-2 py-0.5 rounded-full min-w-[1.5rem] text-center">42</span>
</div>
```

### Notification Badge (numero)

```html
<span class="absolute -top-1 -right-1 bg-red-500 text-white text-xs font-bold w-4 h-4 rounded-full flex items-center justify-center">3</span>
```

---

## Empty State

```html
<div class="flex flex-col items-center justify-center py-16 text-center">
  <svg class="w-12 h-12 text-gray-300 mb-4" ...></svg>
  <p class="text-sm text-gray-500 mb-1">No hay datos disponibles</p>
  <p class="text-xs text-gray-400">Intenta con otra busqueda</p>
</div>
```

---

## Error State

```html
<div class="rounded-xl border border-red-200 bg-red-50 p-6 text-center">
  <svg class="w-8 h-8 text-red-400 mx-auto mb-3" ...></svg>
  <p class="text-sm text-red-700 font-medium mb-1">Error al cargar datos</p>
  <p class="text-xs text-red-500">Descripcion del error</p>
</div>
```

---

## Reglas

1. Toasts: siempre `rounded-xl`, con icono SVG 5x5, slide desde la derecha
2. Loading: usar dots para operaciones cortas, spinner SVG para largas
3. Badges: `rounded-full` siempre, `text-xs font-medium`
4. Empty states: icono grande (`w-12`), texto `text-gray-500`, centrado
5. Nunca usar `alert()` o `confirm()` del navegador
