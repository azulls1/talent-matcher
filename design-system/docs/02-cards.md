# 02 — Cards y Glassmorphism

## Card Base

La card estandar usa fondo blanco con sombra sutil y borde casi invisible.

```html
<div class="bg-white rounded-xl border border-gray-100 shadow-soft p-6 transition-all duration-300 hover:shadow-blue-lg hover:-translate-y-px">
  <!-- contenido -->
</div>
```

### CSS para `shadow-soft` y `shadow-blue-lg` (ya incluidos en `styles.css`):
```css
.shadow-soft {
  box-shadow: 0 1px 2px rgba(0,0,0,0.03), 0 4px 12px -2px rgba(0,0,0,0.06), 0 12px 24px -4px rgba(0,0,0,0.04);
}
.shadow-blue-lg {
  box-shadow: 0 1px 3px rgba(4,32,44,0.04), 0 8px 24px -4px rgba(4,32,44,0.15), 0 16px 40px -8px rgba(4,32,44,0.08);
}
```

---

## Glassmorphism Card

Efecto vidrio semi-transparente con blur.

```html
<div class="glass rounded-xl p-6">
  <!-- contenido -->
</div>
```

### Variantes de glass

| Clase | Background | Blur | Uso |
|-------|-----------|------|-----|
| `.glass` | `rgba(255,255,255,0.7)` | `blur(20px) saturate(180%)` | Cards flotantes |
| `.glass-strong` | `rgba(255,255,255,0.85)` | `blur(24px) saturate(200%)` | Navbar, sidebar |

---

## Stat Card (KPI)

```html
<div class="p-5 rounded-xl bg-white border border-gray-100 shadow-md hover:shadow-lg transition-shadow">
  <p class="text-xs font-semibold uppercase tracking-wider text-gray-500 mb-1">Label</p>
  <p class="text-2xl font-bold text-[#04202C]">1,234</p>
  <p class="text-xs text-gray-500 mt-1">Descripcion</p>
</div>
```

---

## Section Card (contenedor de seccion)

```html
<div class="rounded-2xl border border-gray-200 bg-white p-6 sm:p-10">
  <h2 class="text-xl font-bold text-gray-900 mb-4">Titulo de Seccion</h2>
  <!-- contenido -->
</div>
```

---

## Hero Card (fondo gradiente oscuro)

```html
<div class="relative overflow-hidden rounded-2xl" style="background: linear-gradient(135deg, #04202C 0%, #304040 40%, #021519 100%);">
  <div class="relative z-10 px-6 py-10 sm:px-10 sm:py-14 text-center">
    <h1 class="text-2xl sm:text-4xl font-bold text-white mb-3">Titulo</h1>
    <p class="text-sm sm:text-base text-gray-300 max-w-2xl mx-auto">Descripcion del hero</p>
  </div>
</div>
```

### Texto sobre fondo oscuro

| Elemento | Clases |
|----------|--------|
| Titulo | `text-white font-bold` |
| Subtitulo | `text-gray-300` o `text-[#C9D1C8]` |
| Parrafo | `text-gray-400 leading-relaxed` |
| Link | `text-[#9EADA3] hover:text-white transition` |

---

## Feature Card (con icono y hover)

```html
<div class="group p-5 rounded-xl bg-white border border-gray-100 hover:border-[#5B7065]/40 shadow-sm hover:shadow-lg transition-all duration-300">
  <div class="w-10 h-10 rounded-lg bg-[#04202C]/10 text-[#04202C] flex items-center justify-center mb-3 group-hover:bg-[#04202C] group-hover:text-white transition-colors duration-300">
    <svg class="w-5 h-5" ...></svg>
  </div>
  <h3 class="text-sm font-semibold text-gray-800 mb-1">Feature</h3>
  <p class="text-xs text-gray-500">Descripcion de la feature</p>
</div>
```

---

## Reglas

1. Cards siempre usan `bg-white`, nunca fondo gris
2. Border por defecto: `border border-gray-100` (casi invisible)
3. Border radius: `rounded-xl` (12px) para cards, `rounded-2xl` (16px) para secciones
4. Hover: agregar `hover:shadow-lg` y opcionalmente `hover:-translate-y-px`
5. Padding: `p-5` para cards compactas, `p-6` para normales, `p-6 sm:p-10` para secciones
