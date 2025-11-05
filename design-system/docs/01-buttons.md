# 01 — Buttons

## Primary Button (filled)

El boton principal usa `#04202C` como fondo.

```html
<button class="px-5 py-2 bg-[#04202C] text-white text-sm font-medium rounded-lg shadow-sm hover:bg-[#1A3036] transition-all duration-200 disabled:opacity-50 disabled:cursor-not-allowed">
  Accion Principal
</button>
```

### Con icono (SVG inline a la izquierda)

```html
<button class="flex items-center gap-1.5 px-5 py-2 bg-[#04202C] text-white text-sm font-medium rounded-lg shadow-sm hover:bg-[#1A3036] transition-all duration-200 disabled:opacity-50 disabled:cursor-not-allowed">
  <svg class="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor"><!-- icono --></svg>
  Accion
</button>
```

---

## Secondary Button (outlined)

```html
<button class="px-4 py-2 text-sm text-gray-700 bg-white border border-gray-200 rounded-lg hover:bg-gray-100 transition-all duration-200 disabled:opacity-50 disabled:cursor-not-allowed">
  Accion Secundaria
</button>
```

---

## Tertiary / Ghost Button

```html
<button class="px-4 py-1.5 text-xs text-gray-700 border border-gray-200 rounded-lg hover:bg-gray-50 transition-all duration-200">
  Ver mas
</button>
```

---

## Icon Button (solo icono)

```html
<button class="w-8 h-8 flex items-center justify-center rounded-lg text-gray-600 hover:bg-gray-100 hover:text-[#04202C] transition-all duration-200">
  <svg class="w-4 h-4" ...></svg>
</button>
```

### Icon Button con scale

```html
<button class="w-5 h-5 rounded-lg flex items-center justify-center text-xs font-medium hover:scale-110 transition-transform duration-300">
  <svg ...></svg>
</button>
```

---

## Download / Action Button (grande)

```html
<button class="inline-flex items-center gap-2 px-5 py-2.5 sm:px-6 sm:py-3 rounded-xl bg-[#04202C] text-white font-semibold text-sm shadow-lg hover:shadow-xl hover:-translate-y-0.5 active:scale-95 transition-all duration-200">
  <svg class="w-5 h-5" ...></svg>
  Descargar
</button>
```

---

## Danger Button

```html
<button class="px-4 py-2 text-sm text-red-600 bg-red-50 border border-red-200 rounded-lg hover:bg-red-100 transition-all duration-200">
  Eliminar
</button>
```

---

## Estados

| Estado | Clases |
|--------|--------|
| Disabled | `disabled:opacity-50 disabled:cursor-not-allowed` |
| Loading | `opacity-70 pointer-events-none` (agregar spinner SVG) |
| Active/Pressed | `active:scale-95` |
| Focus | `focus:ring-2 focus:ring-[#04202C] focus:border-transparent` |

---

## Reglas

1. **Siempre** usar `transition-all duration-200` en botones
2. **Siempre** incluir `disabled:opacity-50 disabled:cursor-not-allowed`
3. Iconos SVG inline, **nunca** HTML entities
4. El color primario de boton es `#04202C`, hover es `#1A3036`
5. Bordes redondeados: `rounded-lg` (8px) para botones normales, `rounded-xl` (12px) para CTAs grandes
