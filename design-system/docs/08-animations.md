# 08 — Animations: Keyframes, Transitions, Micro-interactions

## Easing Tokens

```css
:root {
  --ease-apple:  cubic-bezier(0.25, 0.1, 0.25, 1);   /* Suave, Apple-like */
  --ease-spring: cubic-bezier(0.34, 1.56, 0.64, 1);   /* Rebote sutil */
}
```

| Easing | Variable | Uso |
|--------|----------|-----|
| Apple | `--ease-apple` | Transiciones generales, fade, slide |
| Spring | `--ease-spring` | Botones, modales, elementos interactivos |

---

## Duration Tokens

```css
:root {
  --duration-fast:   150ms;   /* Hover, toggle */
  --duration-normal: 200ms;   /* Transiciones estandar */
  --duration-slow:   300ms;   /* Animaciones de entrada */
  --stagger-delay:   60ms;    /* Delay entre items */
}
```

---

## Keyframes

### fadeIn (sutil, 4px)
```css
@keyframes fadeIn {
  from { opacity: 0; transform: translateY(4px); }
  to   { opacity: 1; transform: none; }
}
```

### fadeInUp (medio, 10px)
```css
@keyframes fadeInUp {
  from { opacity: 0; transform: translateY(10px); }
  to   { opacity: 1; transform: none; }
}
```

### scaleIn (zoom sutil)
```css
@keyframes scaleIn {
  from { opacity: 0; transform: scale(0.95); }
  to   { opacity: 1; transform: none; }
}
```

### slideUp (pronunciado, 16px)
```css
@keyframes slideUp {
  from { opacity: 0; transform: translateY(16px); }
  to   { opacity: 1; transform: none; }
}
```

### slideInLeft
```css
@keyframes slideInLeft {
  from { opacity: 0; transform: translateX(-12px); }
  to   { opacity: 1; transform: none; }
}
```

### slideInRight
```css
@keyframes slideInRight {
  from { opacity: 0; transform: translateX(12px); }
  to   { opacity: 1; transform: none; }
}
```

### pulseGlow (indicador activo)
```css
@keyframes pulseGlow {
  0%, 100% { box-shadow: 0 0 0 0 rgba(4, 32, 44, 0.3); }
  50%      { box-shadow: 0 0 0 6px rgba(4, 32, 44, 0); }
}
```

### shimmer (skeleton loading)
```css
@keyframes shimmer {
  0%   { background-position: -200% 0; }
  100% { background-position: 200% 0; }
}
```

### pulseDot (loading dots)
```css
@keyframes pulseDot {
  0%, 80%, 100% { opacity: 0.3; transform: scale(0.8); }
  40% { opacity: 1; transform: scale(1); }
}
```

---

## Utility Classes

```css
.animate-fadeIn      { animation: fadeIn 300ms var(--ease-apple) backwards; }
.animate-fadeInUp    { animation: fadeInUp 300ms var(--ease-apple) backwards; }
.animate-scaleIn     { animation: scaleIn 300ms var(--ease-apple) backwards; }
.animate-slideUp     { animation: slideUp 400ms var(--ease-apple) backwards; }
.animate-slideInLeft { animation: slideInLeft 300ms var(--ease-apple) backwards; }
.animate-slideInRight{ animation: slideInRight 300ms var(--ease-apple) backwards; }
```

---

## Stagger Children

Aplica delays escalonados a los hijos directos de un contenedor.

```css
/* Soporta hasta 20 hijos con 60ms de delay entre cada uno */
.stagger-children > *:nth-child(1)  { animation-delay: 60ms; }
.stagger-children > *:nth-child(2)  { animation-delay: 120ms; }
.stagger-children > *:nth-child(3)  { animation-delay: 180ms; }
/* ... hasta nth-child(20) { animation-delay: 1200ms; } */
```

### Uso con grid de cards

```html
<div class="grid grid-cols-2 sm:grid-cols-4 gap-4 stagger-children">
  <div class="animate-fadeInUp p-5 rounded-xl bg-white border border-gray-100">Card 1</div>
  <div class="animate-fadeInUp p-5 rounded-xl bg-white border border-gray-100">Card 2</div>
  <div class="animate-fadeInUp p-5 rounded-xl bg-white border border-gray-100">Card 3</div>
  <div class="animate-fadeInUp p-5 rounded-xl bg-white border border-gray-100">Card 4</div>
</div>
```

---

## Hover Transitions

### Card Hover (elevacion)
```html
<div class="transition-all duration-300 hover:shadow-lg hover:-translate-y-px">
```

### Button Hover (escala)
```html
<button class="active:scale-95 transition-all duration-200">
```

### Link Hover (color)
```html
<a class="text-gray-600 hover:text-[#04202C] transition-colors duration-200">
```

### Icon Button Hover (background)
```html
<button class="hover:bg-[#04202C]/5 transition-all duration-200">
```

### Feature Card Icon (color swap)
```html
<div class="bg-[#04202C]/10 text-[#04202C] group-hover:bg-[#04202C] group-hover:text-white transition-colors duration-300">
```

---

## Sidebar Link Hover (translateX)

```css
.sidebar-link:hover {
  transform: translateX(2px);
  transition: all 0.2s ease;
}
```

---

## Toast Animations

```
Entrada: opacity-0 translate-x-4  →  opacity-100 translate-x-0
Salida:  opacity-100 translate-x-0  →  opacity-0 translate-x-4
Duracion: 300ms ease-out
```

---

## Reglas

1. **Todas** las animaciones usan `--ease-apple` por defecto
2. `backwards` fill-mode para que arranquen desde estado inicial
3. Stagger: `60ms` entre cada item (soporta hasta 20 items)
4. Hover: `duration-200` para interacciones, `duration-300` para cards
5. Nunca animar mas de `16px` de traslacion (mantener sutil)
6. Usar `transform` y `opacity` (GPU-accelerated), evitar animar `width`/`height`
7. `active:scale-95` en botones para feedback tactil
