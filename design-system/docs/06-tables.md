# 06 — Tables: Data Grid, Headers, Pagination

## Table Base

```html
<div class="overflow-x-auto rounded-xl border border-gray-200">
  <table class="w-full text-sm text-left">
    <thead>
      <tr class="bg-gray-50 border-b border-gray-200">
        <th class="px-4 py-3 text-xs font-semibold uppercase tracking-wider text-gray-500">Columna</th>
        <th class="px-4 py-3 text-xs font-semibold uppercase tracking-wider text-gray-500">Datos</th>
        <th class="px-4 py-3 text-xs font-semibold uppercase tracking-wider text-gray-500">Acciones</th>
      </tr>
    </thead>
    <tbody class="divide-y divide-gray-100">
      <tr class="hover:bg-gray-50/50 transition-colors">
        <td class="px-4 py-3 text-gray-900">Valor</td>
        <td class="px-4 py-3 text-gray-600">Dato</td>
        <td class="px-4 py-3"><!-- acciones --></td>
      </tr>
    </tbody>
  </table>
</div>
```

---

## Header de Tabla

```html
<th class="px-4 py-3 text-xs font-semibold uppercase tracking-wider text-gray-500">
  Nombre Columna
</th>
```

### Header Sortable

```html
<th class="px-4 py-3 text-xs font-semibold uppercase tracking-wider text-gray-500 cursor-pointer hover:text-[#04202C] transition-colors select-none">
  <div class="flex items-center gap-1">
    Columna
    <svg class="w-3 h-3" fill="none" viewBox="0 0 24 24" stroke="currentColor">
      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 11l5-5m0 0l5 5"/>
    </svg>
  </div>
</th>
```

---

## Celda con Mono (datos tecnicos)

```html
<td class="px-4 py-3 font-mono text-xs text-[#04202C]">VMIP3S0</td>
```

## Celda con Badge

```html
<td class="px-4 py-3">
  <span class="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-xs font-medium bg-emerald-50 text-emerald-600">
    <span class="w-1.5 h-1.5 rounded-full bg-emerald-500"></span>
    Activo
  </span>
</td>
```

---

## Zebra Striping (alternativa)

```html
<tbody>
  <tr class="bg-white hover:bg-gray-50/50 transition-colors">...</tr>
  <tr class="bg-gray-50/30 hover:bg-gray-50/50 transition-colors">...</tr>
  <tr class="bg-white hover:bg-gray-50/50 transition-colors">...</tr>
</tbody>
```

En Angular con `@for`:
```html
@for (item of items; track item.id; let i = $index) {
  <tr [class]="i % 2 === 0 ? 'bg-white' : 'bg-gray-50/30'" class="hover:bg-gray-50/50 transition-colors">
    ...
  </tr>
}
```

---

## Row con Hover Highlight

```html
<tr class="group hover:bg-[#04202C]/[0.02] transition-colors duration-150">
  <td class="px-4 py-3 text-gray-900 group-hover:text-[#04202C]">Texto</td>
</tr>
```

---

## Table Footer (resumen)

```html
<tfoot>
  <tr class="bg-gray-50 border-t border-gray-200">
    <td class="px-4 py-3 text-xs font-semibold text-gray-700" colspan="2">Total</td>
    <td class="px-4 py-3 text-xs font-bold text-[#04202C]">1,234</td>
  </tr>
</tfoot>
```

---

## Pagination

```html
<div class="flex items-center justify-between px-4 py-3 border-t border-gray-200">
  <!-- Info -->
  <span class="text-xs text-gray-500">
    Mostrando <span class="font-medium text-gray-700">1-10</span> de <span class="font-medium text-gray-700">234</span>
  </span>

  <!-- Controles -->
  <div class="flex items-center gap-1">
    <button class="w-8 h-8 flex items-center justify-center rounded-lg text-gray-600 hover:bg-gray-100 transition disabled:opacity-40" disabled>
      <svg class="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 19l-7-7 7-7"/>
      </svg>
    </button>

    <button class="w-8 h-8 flex items-center justify-center rounded-lg text-xs font-medium bg-[#04202C] text-white">1</button>
    <button class="w-8 h-8 flex items-center justify-center rounded-lg text-xs font-medium text-gray-600 hover:bg-gray-100 transition">2</button>
    <button class="w-8 h-8 flex items-center justify-center rounded-lg text-xs font-medium text-gray-600 hover:bg-gray-100 transition">3</button>

    <button class="w-8 h-8 flex items-center justify-center rounded-lg text-gray-600 hover:bg-gray-100 transition">
      <svg class="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/>
      </svg>
    </button>
  </div>
</div>
```

### Rows per Page Select

```html
<div class="flex items-center gap-2">
  <span class="text-xs text-gray-500">Filas:</span>
  <select class="rounded-lg border border-gray-200 bg-white px-2 py-1 text-xs text-gray-800 focus:ring-2 focus:ring-[#04202C]/30 outline-none">
    <option>10</option>
    <option>25</option>
    <option>50</option>
  </select>
</div>
```

---

## Compact Table (alta densidad)

```html
<table class="w-full text-xs text-left">
  <thead>
    <tr class="bg-gray-50 border-b border-gray-200">
      <th class="px-3 py-2 text-xs font-semibold uppercase tracking-wider text-gray-500">Col</th>
    </tr>
  </thead>
  <tbody class="divide-y divide-gray-100">
    <tr class="hover:bg-gray-50/50 transition-colors">
      <td class="px-3 py-1.5 text-gray-900">Valor</td>
    </tr>
  </tbody>
</table>
```

---

## Reglas

1. Tablas siempre dentro de `overflow-x-auto rounded-xl border border-gray-200`
2. Headers: `text-xs font-semibold uppercase tracking-wider text-gray-500`
3. Body rows: `divide-y divide-gray-100`, hover con `hover:bg-gray-50/50`
4. Datos tecnicos (tags, codigos): `font-mono text-xs text-[#04202C]`
5. Pagina activa en paginacion: `bg-[#04202C] text-white`
6. Nunca usar bordes gruesos ni colores fuertes en filas
