# 11 — Page Patterns: Layouts Completos

## Dashboard Page

```html
<main class="flex-1 p-4 sm:p-6 lg:p-8">
  <div class="max-w-7xl mx-auto">
    <!-- Page Header -->
    <div class="mb-6 sm:mb-8">
      <h1 class="text-xl sm:text-2xl font-bold text-gray-900 font-display">Dashboard</h1>
      <p class="text-sm text-gray-500 mt-1">Resumen general del sistema</p>
    </div>

    <!-- KPI Grid -->
    <div class="grid grid-cols-2 sm:grid-cols-4 gap-4 mb-6 stagger-children">
      <div class="card-stat animate-fadeInUp">
        <div class="card-stat__label">Total</div>
        <div class="card-stat__value">1,234</div>
        <div class="card-stat__desc">+12% vs mes anterior</div>
      </div>
      <!-- ... mas stats -->
    </div>

    <!-- Content Grid -->
    <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
      <!-- Tabla principal (2/3) -->
      <div class="lg:col-span-2">
        <div class="card-section">
          <h2 class="text-lg font-semibold text-gray-900 mb-4">Datos Recientes</h2>
          <div class="table-wrapper">
            <table class="table">...</table>
          </div>
        </div>
      </div>

      <!-- Sidebar cards (1/3) -->
      <div class="space-y-4">
        <div class="card-compact">
          <h3 class="text-sm font-semibold text-gray-800 mb-3">Actividad</h3>
          <!-- lista -->
        </div>
      </div>
    </div>
  </div>
</main>
```

---

## Login Page

```html
<div class="min-h-screen bg-gray-50 flex items-center justify-center p-4">
  <div class="w-full max-w-sm">
    <!-- Logo -->
    <div class="text-center mb-8">
      <h1 class="text-2xl font-bold text-[#04202C] font-display">App Name</h1>
      <p class="text-sm text-gray-500 mt-1">Inicia sesion para continuar</p>
    </div>

    <!-- Form Card -->
    <div class="bg-white rounded-2xl border border-gray-100 shadow-soft p-6 sm:p-8">
      <div class="space-y-4">
        <div>
          <label class="label">Correo electronico</label>
          <input class="input" type="email" placeholder="tu@correo.com">
        </div>
        <div>
          <label class="label">Contrasena</label>
          <input class="input" type="password" placeholder="********">
        </div>

        <button class="btn btn-primary w-full">Iniciar Sesion</button>
      </div>

      <div class="mt-6 text-center">
        <a class="text-sm text-[#5B7065] hover:text-[#04202C] transition">Olvidaste tu contrasena?</a>
      </div>
    </div>

    <!-- Footer -->
    <p class="text-center text-xs text-gray-400 mt-6">
      No tienes cuenta? <a class="text-[#04202C] font-medium hover:underline">Registrate</a>
    </p>
  </div>
</div>
```

---

## Settings Page

```html
<main class="flex-1 p-4 sm:p-6 lg:p-8">
  <div class="max-w-3xl mx-auto">
    <h1 class="text-xl font-bold text-gray-900 font-display mb-6">Configuracion</h1>

    <!-- Section -->
    <div class="card-section mb-6">
      <h2 class="text-base font-semibold text-gray-900 mb-4">Perfil</h2>

      <div class="space-y-4">
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div>
            <label class="label">Nombre</label>
            <input class="input" value="Samael Hernandez">
          </div>
          <div>
            <label class="label">Email</label>
            <input class="input" type="email" value="samael@example.com">
          </div>
        </div>

        <div>
          <label class="label">Bio</label>
          <textarea class="textarea" rows="3" placeholder="Escribe algo sobre ti..."></textarea>
        </div>
      </div>
    </div>

    <!-- Danger Zone -->
    <div class="rounded-2xl border border-red-200 bg-red-50/50 p-6">
      <h2 class="text-base font-semibold text-red-800 mb-2">Zona de peligro</h2>
      <p class="text-sm text-red-600 mb-4">Estas acciones son irreversibles.</p>
      <button class="btn btn-danger">Eliminar cuenta</button>
    </div>

    <!-- Save bar -->
    <div class="sticky bottom-0 mt-6 py-4 flex justify-end gap-3 bg-gray-50/80 backdrop-blur-sm border-t border-gray-200">
      <button class="btn btn-secondary">Cancelar</button>
      <button class="btn btn-primary">Guardar cambios</button>
    </div>
  </div>
</main>
```

---

## List / Search Page

```html
<main class="flex-1 p-4 sm:p-6 lg:p-8">
  <div class="max-w-5xl mx-auto">
    <!-- Header con search -->
    <div class="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-6">
      <h1 class="text-xl font-bold text-gray-900 font-display">Elementos</h1>

      <div class="flex gap-3">
        <div class="relative flex-1 sm:w-64">
          <svg class="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-gray-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"/>
          </svg>
          <input class="input pl-10" placeholder="Buscar...">
        </div>
        <button class="btn btn-primary">
          <svg class="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4"/>
          </svg>
          Nuevo
        </button>
      </div>
    </div>

    <!-- Filters -->
    <div class="flex items-center gap-2 mb-4 overflow-x-auto">
      <button class="px-3 py-1.5 text-xs font-medium rounded-full bg-[#04202C] text-white">Todos</button>
      <button class="px-3 py-1.5 text-xs font-medium rounded-full border border-gray-200 text-gray-600 hover:bg-gray-50 transition">Activos</button>
      <button class="px-3 py-1.5 text-xs font-medium rounded-full border border-gray-200 text-gray-600 hover:bg-gray-50 transition">Archivados</button>
    </div>

    <!-- Table -->
    <div class="table-wrapper">
      <table class="table">
        <thead>
          <tr>
            <th>Nombre</th>
            <th>Estado</th>
            <th>Fecha</th>
            <th>Acciones</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td class="font-medium text-gray-900">Elemento 1</td>
            <td><span class="badge badge-active">Activo</span></td>
            <td class="text-gray-500">11 Mar 2026</td>
            <td>
              <button class="btn btn-icon"><svg class="w-4 h-4">...</svg></button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- Pagination -->
    <div class="flex items-center justify-between mt-4">
      <span class="text-xs text-gray-500">1-10 de 234</span>
      <div class="pagination">
        <button class="pagination__btn" disabled>&larr;</button>
        <button class="pagination__btn active">1</button>
        <button class="pagination__btn">2</button>
        <button class="pagination__btn">3</button>
        <button class="pagination__btn">&rarr;</button>
      </div>
    </div>
  </div>
</main>
```

---

## Detail / View Page

```html
<main class="flex-1 p-4 sm:p-6 lg:p-8">
  <div class="max-w-4xl mx-auto">
    <!-- Breadcrumb -->
    <nav class="breadcrumb">
      <a href="#">Inicio</a>
      <span>/</span>
      <a href="#">Elementos</a>
      <span>/</span>
      <span class="breadcrumb__current">Detalle</span>
    </nav>

    <!-- Hero Card -->
    <div class="card-hero mb-6">
      <h1 class="card-hero__title">Titulo del Elemento</h1>
      <p class="card-hero__desc">Descripcion detallada del elemento con contexto.</p>
    </div>

    <!-- Content sections -->
    <div class="space-y-6">
      <div class="card-section">
        <h2 class="text-lg font-semibold text-gray-900 mb-4">Informacion</h2>

        <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div>
            <span class="text-xs text-gray-500 uppercase tracking-wider">Campo</span>
            <p class="text-sm text-gray-900 mt-0.5">Valor del campo</p>
          </div>
          <div>
            <span class="text-xs text-gray-500 uppercase tracking-wider">Otro campo</span>
            <p class="text-sm text-gray-900 mt-0.5">Otro valor</p>
          </div>
        </div>
      </div>

      <div class="card-section">
        <h2 class="text-lg font-semibold text-gray-900 mb-4">Historial</h2>
        <!-- timeline o tabla -->
      </div>
    </div>
  </div>
</main>
```

---

## Error Page (404 / 500)

```html
<div class="min-h-screen bg-gray-50 flex items-center justify-center p-4">
  <div class="text-center">
    <p class="text-6xl font-bold text-[#04202C] font-display mb-2">404</p>
    <h1 class="text-xl font-semibold text-gray-900 mb-2">Pagina no encontrada</h1>
    <p class="text-sm text-gray-500 mb-6 max-w-sm mx-auto">
      La pagina que buscas no existe o fue movida.
    </p>
    <a href="/" class="btn btn-primary">Volver al inicio</a>
  </div>
</div>
```

---

## Reglas de Patrones

1. Paginas siempre con `max-w-*` centrado (`3xl` para forms, `5xl` para listas, `7xl` para dashboards)
2. Header de pagina: `h1` + descripcion `text-sm text-gray-500`, `mb-6 sm:mb-8`
3. Secciones con `space-y-6` entre ellas
4. Sticky action bars: `bg-gray-50/80 backdrop-blur-sm`
5. Filters como pills: `rounded-full`, activo `bg-[#04202C] text-white`
6. Login: centrado vertical + horizontal, `max-w-sm`
