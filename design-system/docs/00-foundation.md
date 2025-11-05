# 00 — Foundation: Colores, Tipografia y Tokens

## Paleta de Colores "Forest"

Paleta nature-inspired de verdes apagados. Solo light mode.

### Colores Primarios

| Nombre | Hex | Uso |
|--------|-----|-----|
| **Forest** | `#04202C` | Texto principal, botones primarios, acentos fuertes |
| **Evergreen** | `#304040` | Textos secundarios, fondos oscuros, gradientes |
| **Pine** | `#5B7065` | Acentos medios, iconos, bordes hover |
| **Fog** | `#C9D1C8` | Fondos suaves, bordes claros, divisores |

### Escala Completa (Gray Override)

En Tailwind v4, se remapean `gray`, `slate` y `violet` a tonos forest:

```
50:  #F7F8F7   — Fondo de pagina (body)
100: #EFF2F0   — Fondo de secciones
200: #DFE4E0   — Bordes suaves
300: #C9D1C8   — Fog (divisores, placeholders)
400: #9EADA3   — Texto deshabilitado
500: #7D8F84   — Texto secundario
600: #5B7065   — Pine (iconos, labels)
700: #304040   — Evergreen (subtitulos)
800: #1A3036   — Texto fuerte
900: #04202C   — Forest (titulos, botones)
950: #021519   — Super dark (solo gradientes)
```

### Colores Semanticos

| Contexto | Fondo | Texto | Borde |
|----------|-------|-------|-------|
| Success | `bg-emerald-50` | `text-emerald-600` | `border-emerald-200` |
| Error | `bg-red-50` | `text-red-800` | `border-red-200` |
| Warning | `bg-yellow-50` | `text-yellow-700` | `border-yellow-200` |
| Info | `bg-blue-50` | `text-blue-700` | `border-blue-200` |

---

## Tipografia

### Familias

| Rol | Font | Peso | Clase |
|-----|------|------|-------|
| **Display / Headings** | Sora | 300, 600, 700 | `.font-display` |
| **Body / UI** | DM Sans | 400, 500 | Default en `body` |
| **Code / Monospace** | JetBrains Mono | 400, 500 | `.font-mono` |

### Google Fonts URL

```html
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@300;600;700&family=DM+Sans:wght@400;500&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
```

### Escala Tipografica

| Elemento | Clases | Ejemplo |
|----------|--------|---------|
| H1 (pagina) | `text-2xl sm:text-3xl lg:text-4xl font-bold text-[#04202C]` | Titulo de pagina |
| H2 (seccion) | `text-xl sm:text-2xl font-bold text-gray-900` | Seccion principal |
| H3 (subseccion) | `text-base sm:text-lg font-semibold text-gray-900` | Card header |
| H4 (label) | `text-sm font-semibold text-gray-800` | Grupo de campos |
| Body | `text-sm text-gray-700` | Parrafo normal |
| Small | `text-xs text-gray-700` | Texto auxiliar |
| Caption | `text-xs font-semibold uppercase tracking-wider text-gray-800` | Labels de stats |
| Code | `font-mono text-xs text-gray-800` | Codigo inline |
| Lead | `text-sm sm:text-base text-gray-500 leading-relaxed` | Intro de seccion |

**Regla**: Nunca usar fuente menor a 12px (`text-xs` es el minimo).

---

## Design Tokens (CSS Custom Properties)

```css
:root {
  /* Primary forest scale */
  --primary-50:  #EFF2F0;
  --primary-100: #DFE4E0;
  --primary-200: #C9D1C8;
  --primary-300: #9EADA3;
  --primary-400: #7D8F84;
  --primary-500: #5B7065;
  --primary-600: #466053;
  --primary-700: #304040;
  --primary-800: #1A3036;
  --primary-900: #04202C;

  /* Accent — pine */
  --accent: #5B7065;
  --accent-light: #9EADA3;
  --accent-dark: #304040;

  /* Animation tokens */
  --ease-apple: cubic-bezier(0.25, 0.1, 0.25, 1);
  --ease-spring: cubic-bezier(0.34, 1.56, 0.64, 1);
  --duration-fast: 150ms;
  --duration-normal: 200ms;
  --duration-slow: 300ms;
  --stagger-delay: 60ms;
}
```

---

## Gradientes

| Nombre | CSS | Uso |
|--------|-----|-----|
| Primary | `linear-gradient(135deg, #04202C 0%, #5B7065 100%)` | Botones especiales |
| Accent | `linear-gradient(135deg, #04202C 0%, #304040 50%, #5B7065 100%)` | Fondos decorativos |
| Hero | `linear-gradient(135deg, #04202C 0%, #304040 40%, #021519 100%)` | Hero sections |

---

## Sombras

| Nombre | CSS | Uso |
|--------|-----|-----|
| `shadow-soft` | `0 1px 2px rgba(0,0,0,0.03), 0 4px 12px -2px rgba(0,0,0,0.06)` | Cards en reposo |
| `shadow-blue` | `0 1px 2px rgba(4,32,44,0.04), 0 4px 12px -2px rgba(4,32,44,0.12)` | Cards con tinte forest |
| `shadow-blue-lg` | `0 1px 3px rgba(4,32,44,0.04), 0 8px 24px -4px rgba(4,32,44,0.15)` | Cards hover / elevadas |

---

## Border Radius

| Token | Valor | Uso |
|-------|-------|-----|
| `rounded` | 4px | Badges pequenos |
| `rounded-lg` | 8px | Botones, inputs |
| `rounded-xl` | 12px | Cards, toasts |
| `rounded-2xl` | 16px | Secciones grandes, hero |
| `rounded-full` | 9999px | Chips, avatares |
