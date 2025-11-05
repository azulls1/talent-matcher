# 03 — Forms: Inputs, Selects, Search

## Text Input

```html
<input type="text"
  class="w-full px-4 py-2.5 rounded-lg border border-gray-300 bg-white text-gray-900 text-sm focus:ring-2 focus:ring-[#04202C] focus:border-transparent outline-none transition"
  placeholder="Escribe aqui...">
```

---

## Input con Label

```html
<div>
  <label class="block text-sm font-medium text-gray-700 mb-1.5">Nombre del campo</label>
  <input type="text"
    class="w-full px-4 py-2.5 rounded-lg border border-gray-300 bg-white text-gray-900 text-sm focus:ring-2 focus:ring-[#04202C] focus:border-transparent outline-none transition"
    placeholder="Placeholder...">
</div>
```

---

## Input con Icono (izquierda)

```html
<div class="relative">
  <svg class="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-gray-400" ...></svg>
  <input type="text"
    class="w-full pl-10 pr-4 py-2 rounded-lg border border-gray-200 bg-white text-sm text-gray-800 focus:ring-2 focus:ring-[#04202C]/30 focus:border-[#04202C] outline-none transition"
    placeholder="Buscar...">
</div>
```

---

## Search Bar (con boton)

```html
<form class="flex gap-3">
  <input type="text"
    class="flex-1 px-4 py-2.5 rounded-lg border border-gray-300 bg-white text-gray-900 text-sm focus:ring-2 focus:ring-[#04202C] focus:border-transparent outline-none transition"
    placeholder="Buscar palabra...">
  <button type="submit"
    class="px-5 py-2 bg-[#04202C] text-white text-sm font-medium rounded-lg shadow-sm hover:bg-[#1A3036] transition-all duration-200 disabled:opacity-50 disabled:cursor-not-allowed">
    Buscar
  </button>
</form>
```

---

## Number Input

```html
<input type="number" min="1" max="100"
  class="w-full px-3 py-2 rounded-lg border border-gray-300 bg-white text-gray-900 text-sm focus:ring-2 focus:ring-[#04202C] focus:border-transparent outline-none transition disabled:opacity-50">
```

---

## Select

```html
<select class="rounded-lg border border-gray-200 bg-white px-3 py-2 text-sm text-gray-800 focus:ring-2 focus:ring-[#04202C]/30 focus:border-[#04202C] outline-none transition">
  <option value="10">10 filas</option>
  <option value="25">25 filas</option>
  <option value="50">50 filas</option>
</select>
```

---

## Textarea

```html
<textarea rows="4"
  class="w-full px-4 py-2.5 rounded-lg border border-gray-300 bg-white text-gray-900 text-sm focus:ring-2 focus:ring-[#04202C] focus:border-transparent outline-none transition resize-y"
  placeholder="Escribe aqui..."></textarea>
```

---

## Estados de Formulario

| Estado | Clases |
|--------|--------|
| Normal | `border-gray-300 bg-white` |
| Focus | `focus:ring-2 focus:ring-[#04202C] focus:border-transparent` |
| Focus (suave) | `focus:ring-2 focus:ring-[#04202C]/30 focus:border-[#04202C]` |
| Disabled | `disabled:opacity-50 disabled:cursor-not-allowed bg-gray-50` |
| Error | `border-red-300 focus:ring-red-500` |

---

## Reglas

1. **Siempre** incluir `outline-none transition` en inputs
2. Focus ring usa `#04202C` (forest) no azul default
3. Padding: `px-4 py-2.5` para inputs normales, `px-3 py-2` para compactos
4. Border radius: `rounded-lg` (8px) para todos los inputs
5. Texto: `text-sm text-gray-900` para valor, `text-gray-400` para placeholder
