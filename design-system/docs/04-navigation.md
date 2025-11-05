# 04 — Navigation: Navbar, Sidebar, Links

## Navbar (Glassmorphism)

Barra superior con efecto vidrio, sticky.

```css
.navbar {
  position: sticky;
  top: 0;
  z-index: 40;
  background: rgba(255, 255, 255, 0.72);
  backdrop-filter: blur(20px) saturate(180%);
  -webkit-backdrop-filter: blur(20px) saturate(180%);
  border-bottom: 1px solid transparent;
  border-image: linear-gradient(to right, transparent, rgba(4, 32, 44, 0.12), transparent) 1;
}
```

### Estructura

```html
<header class="navbar px-4 lg:px-6">
  <div class="flex items-center justify-between h-14">
    <!-- Logo / titulo izquierda -->
    <div class="flex items-center gap-3">
      <span class="text-sm font-semibold text-[#04202C]">Titulo App</span>
    </div>

    <!-- Acciones derecha -->
    <div class="flex items-center gap-2">
      <button class="p-2 rounded-lg hover:bg-[#04202C]/5 transition">
        <svg class="w-4 h-4 text-gray-600" ...></svg>
      </button>
    </div>
  </div>
</header>
```

---

## Sidebar (Glassmorphism)

Panel lateral con navegacion.

```css
.sidebar {
  position: fixed;
  top: 0;
  left: 0;
  height: 100vh;
  width: 240px;
  background: rgba(250, 251, 252, 0.8);
  backdrop-filter: blur(20px) saturate(180%);
  -webkit-backdrop-filter: blur(20px) saturate(180%);
  border-right: 1px solid rgba(0, 0, 0, 0.04);
  z-index: 40;
}
```

### Sidebar Link

```html
<a class="flex items-center gap-2.5 px-3 py-2 rounded-lg text-[13px] font-normal text-gray-600 hover:bg-[#04202C]/5 hover:text-[#04202C] transition-all duration-200 group">
  <svg class="w-[18px] h-[18px] text-gray-400 group-hover:text-[#04202C] transition-colors" ...></svg>
  <span>Dashboard</span>
</a>
```

### Sidebar Link Activo

```html
<a class="flex items-center gap-2.5 px-3 py-2 rounded-lg text-[13px] font-medium bg-[#04202C]/8 text-[#04202C]">
  <svg class="w-[18px] h-[18px] text-[#04202C]" ...></svg>
  <span>Pagina Activa</span>
</a>
```

### Sidebar Link Hover (CSS detallado)

```css
.sidebar-link {
  transition: all 0.2s ease;
}
.sidebar-link:hover {
  background: rgba(4, 32, 44, 0.04);
  color: #04202C;
  transform: translateX(2px);
}
.sidebar-link.active {
  background: rgba(4, 32, 44, 0.08);
  color: #04202C;
  font-weight: 500;
}
```

---

## Mobile Overlay (para sidebar)

```html
<div class="fixed inset-0 z-30 lg:hidden" style="background: rgba(0,0,0,0.3); backdrop-filter: blur(4px);">
</div>
```

---

## Breadcrumbs

```html
<nav class="flex items-center gap-1.5 text-xs text-gray-500 mb-4">
  <a class="hover:text-[#04202C] transition">Inicio</a>
  <span>/</span>
  <span class="text-[#04202C] font-medium">Pagina Actual</span>
</nav>
```

---

## Footer

```html
<footer class="border-t border-gray-200 py-4 px-6 text-center text-xs text-gray-500">
  <p>Proyecto de <span class="font-medium text-gray-700">Equipo</span> &mdash; 2026</p>
</footer>
```

---

## Reglas

1. Navbar y sidebar usan glassmorphism (blur + saturate)
2. Links de navegacion: `text-[13px]` (ligeramente menor que body)
3. Estado activo: `bg-[#04202C]/8 text-[#04202C] font-medium`
4. Estado hover: `bg-[#04202C]/5` (mas sutil que activo)
5. Iconos en sidebar: `w-[18px] h-[18px]`, en navbar: `w-4 h-4`
6. En mobile el sidebar se oculta con overlay blur
7. Z-index: navbar y sidebar `z-40`, overlay `z-30`
