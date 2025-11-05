# 10 — Modals, Dialogs, Dropdowns, Popovers

## Modal / Dialog

### Overlay + Panel

```html
<!-- Overlay -->
<div class="fixed inset-0 z-50 flex items-center justify-center p-4"
     style="background: rgba(0,0,0,0.4); backdrop-filter: blur(4px);">

  <!-- Panel -->
  <div class="bg-white rounded-2xl shadow-blue-lg w-full max-w-md animate-scaleIn">
    <!-- Header -->
    <div class="flex items-center justify-between px-6 pt-6 pb-4">
      <h2 class="text-lg font-semibold text-gray-900 font-display">Titulo del Modal</h2>
      <button class="w-8 h-8 flex items-center justify-center rounded-lg text-gray-400 hover:bg-gray-100 hover:text-gray-600 transition">
        <svg class="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
        </svg>
      </button>
    </div>

    <!-- Body -->
    <div class="px-6 pb-4">
      <p class="text-sm text-gray-600 leading-relaxed">
        Contenido del modal. Puede incluir formularios, texto, o cualquier contenido.
      </p>
    </div>

    <!-- Footer -->
    <div class="flex items-center justify-end gap-3 px-6 py-4 border-t border-gray-100">
      <button class="px-4 py-2 text-sm text-gray-700 bg-white border border-gray-200 rounded-lg hover:bg-gray-100 transition">
        Cancelar
      </button>
      <button class="px-5 py-2 bg-[#04202C] text-white text-sm font-medium rounded-lg hover:bg-[#1A3036] transition">
        Confirmar
      </button>
    </div>
  </div>
</div>
```

---

## Confirm Dialog (destructivo)

```html
<div class="bg-white rounded-2xl shadow-blue-lg w-full max-w-sm animate-scaleIn">
  <div class="p-6 text-center">
    <!-- Icono de advertencia -->
    <div class="w-12 h-12 rounded-full bg-red-50 text-red-500 flex items-center justify-center mx-auto mb-4">
      <svg class="w-6 h-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2"
              d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-2.5L13.732 4c-.77-.833-1.964-.833-2.732 0L4.082 16.5c-.77.833.192 2.5 1.732 2.5z"/>
      </svg>
    </div>
    <h3 class="text-base font-semibold text-gray-900 mb-1">Eliminar elemento</h3>
    <p class="text-sm text-gray-500">Esta accion no se puede deshacer. Se eliminara permanentemente.</p>
  </div>
  <div class="flex gap-3 px-6 pb-6">
    <button class="flex-1 px-4 py-2 text-sm text-gray-700 bg-white border border-gray-200 rounded-lg hover:bg-gray-100 transition">
      Cancelar
    </button>
    <button class="flex-1 px-4 py-2 text-sm text-white bg-red-600 rounded-lg hover:bg-red-700 transition">
      Eliminar
    </button>
  </div>
</div>
```

---

## Dropdown Menu

```html
<div class="relative inline-block">
  <!-- Trigger -->
  <button class="px-3 py-2 text-sm text-gray-700 border border-gray-200 rounded-lg hover:bg-gray-50 transition">
    Opciones
    <svg class="w-4 h-4 inline ml-1" fill="none" viewBox="0 0 24 24" stroke="currentColor">
      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"/>
    </svg>
  </button>

  <!-- Menu -->
  <div class="absolute right-0 mt-2 w-48 bg-white rounded-xl border border-gray-100 shadow-blue-lg py-1 z-50 animate-scaleIn origin-top-right">
    <a class="flex items-center gap-2 px-4 py-2 text-sm text-gray-700 hover:bg-gray-50 transition">
      <svg class="w-4 h-4 text-gray-400" ...></svg>
      Editar
    </a>
    <a class="flex items-center gap-2 px-4 py-2 text-sm text-gray-700 hover:bg-gray-50 transition">
      <svg class="w-4 h-4 text-gray-400" ...></svg>
      Duplicar
    </a>
    <hr class="my-1 border-gray-100">
    <a class="flex items-center gap-2 px-4 py-2 text-sm text-red-600 hover:bg-red-50 transition">
      <svg class="w-4 h-4" ...></svg>
      Eliminar
    </a>
  </div>
</div>
```

---

## Popover / Tooltip

### Tooltip (small)

```html
<div class="relative group">
  <button class="btn btn-icon">
    <svg class="w-4 h-4" ...></svg>
  </button>

  <!-- Tooltip -->
  <div class="absolute bottom-full left-1/2 -translate-x-1/2 mb-2 px-3 py-1.5 bg-[#04202C] text-white text-xs rounded-lg whitespace-nowrap opacity-0 group-hover:opacity-100 transition-opacity pointer-events-none">
    Texto de ayuda
    <!-- Arrow -->
    <div class="absolute top-full left-1/2 -translate-x-1/2 border-4 border-transparent border-t-[#04202C]"></div>
  </div>
</div>
```

### Popover (rich content)

```html
<div class="absolute top-full mt-2 w-64 bg-white rounded-xl border border-gray-100 shadow-blue-lg p-4 z-50 animate-fadeIn">
  <h4 class="text-sm font-semibold text-gray-900 mb-1">Titulo del Popover</h4>
  <p class="text-xs text-gray-500 leading-relaxed">
    Contenido explicativo o controles adicionales.
  </p>
</div>
```

---

## Bottom Sheet (mobile)

```html
<!-- Overlay -->
<div class="fixed inset-0 z-50 lg:hidden" style="background: rgba(0,0,0,0.3);">

  <!-- Sheet -->
  <div class="fixed bottom-0 left-0 right-0 bg-white rounded-t-2xl shadow-blue-lg animate-slideUp max-h-[80vh] overflow-y-auto">
    <!-- Handle -->
    <div class="flex justify-center pt-3 pb-2">
      <div class="w-8 h-1 rounded-full bg-gray-300"></div>
    </div>

    <!-- Content -->
    <div class="px-6 pb-8">
      <h3 class="text-lg font-semibold text-gray-900 mb-4">Titulo</h3>
      <!-- contenido -->
    </div>
  </div>
</div>
```

---

## Focus Trap (accesibilidad)

Los modales DEBEN atrapar el foco para que Tab solo cicle entre los elementos interactivos del modal.

### Implementacion con JavaScript

```js
function trapFocus(modalElement) {
  const focusable = modalElement.querySelectorAll(
    'a[href], button:not([disabled]), input:not([disabled]), select:not([disabled]), textarea:not([disabled]), [tabindex]:not([tabindex="-1"])'
  );
  const first = focusable[0];
  const last = focusable[focusable.length - 1];

  // Focus al primer elemento al abrir
  first?.focus();

  modalElement.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      closeModal(); // tu funcion de cierre
      return;
    }
    if (e.key !== 'Tab') return;

    if (e.shiftKey) {
      // Shift+Tab: si estamos en el primero, ir al ultimo
      if (document.activeElement === first) {
        e.preventDefault();
        last?.focus();
      }
    } else {
      // Tab: si estamos en el ultimo, ir al primero
      if (document.activeElement === last) {
        e.preventDefault();
        first?.focus();
      }
    }
  });
}
```

### Atributos ARIA obligatorios

```html
<div role="dialog"
     aria-modal="true"
     aria-labelledby="modal-title"
     aria-describedby="modal-desc">
  <h2 id="modal-title">Titulo del Modal</h2>
  <p id="modal-desc">Descripcion del contenido.</p>
  <!-- contenido + botones -->
</div>
```

### Checklist de accesibilidad para modales

1. `role="dialog"` + `aria-modal="true"` en el panel
2. `aria-labelledby` apuntando al titulo
3. Focus trap: Tab cicla solo dentro del modal
4. Escape cierra el modal
5. Al cerrar, devolver el foco al elemento que lo abrio
6. Click en overlay cierra el modal

---

## Reglas

1. Overlay: siempre `rgba(0,0,0,0.4)` con `backdrop-filter: blur(4px)`
2. Modal panel: `rounded-2xl shadow-blue-lg max-w-md`
3. Dropdowns: `rounded-xl shadow-blue-lg`, usar `animate-scaleIn origin-top-right`
4. Tooltips: `bg-[#04202C] text-white text-xs rounded-lg`
5. Z-index: modales `z-50`, dropdowns `z-50`, tooltips `z-40`
6. Siempre incluir boton de cerrar (X) en modales
7. Destructive actions: icono rojo centrado + 2 botones (cancelar / accion roja)
8. Bottom sheets: solo en mobile (`lg:hidden`), `rounded-t-2xl`
9. **Focus trap obligatorio** en todos los modales y dialogs
