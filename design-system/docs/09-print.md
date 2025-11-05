# 09 — Print Styles: Clean Report Output

## Print Media Query

```css
@media print {
  /* Hide app chrome */
  app-sidebar, app-navbar, app-root > .min-h-screen > footer,
  .no-print { display: none !important; }

  /* Reset body */
  body { font-size: 12pt !important; background: white !important; }

  /* Full width */
  main, .main-content, #main-content > div {
    margin: 0 !important;
    padding: 0 !important;
    width: 100% !important;
    max-width: 100% !important;
  }

  /* Page breaks */
  .print-break-before { page-break-before: always; }
  .print-break-after  { page-break-after: always; }
  .print-avoid-break  { page-break-inside: avoid; }
}
```

---

## Utility Classes para Print

| Clase | Efecto |
|-------|--------|
| `.no-print` | Oculta el elemento al imprimir |
| `.print-break-before` | Salto de pagina antes del elemento |
| `.print-break-after` | Salto de pagina despues del elemento |
| `.print-avoid-break` | Evita que el elemento se corte entre paginas |

---

## Uso en HTML

### Ocultar sidebar y navbar
```html
<aside class="sidebar no-print">...</aside>
<header class="navbar no-print">...</header>
```

### Forzar salto de pagina entre secciones
```html
<section class="print-avoid-break">
  <h2>Seccion 1</h2>
  <p>Contenido que no se debe cortar...</p>
</section>

<section class="print-break-before print-avoid-break">
  <h2>Seccion 2 (nueva pagina)</h2>
  <p>Contenido...</p>
</section>
```

### Ocultar botones de accion
```html
<div class="flex gap-3 no-print">
  <button>Descargar</button>
  <button>Imprimir</button>
</div>
```

---

## Consideraciones para Tablas

```html
<table class="print-avoid-break">
  <!-- Tablas pequenas no se cortan -->
</table>
```

Para tablas largas, cada fila importante puede tener:
```html
<tr class="print-avoid-break">...</tr>
```

---

## Tipografia Print

| Elemento | Screen | Print |
|----------|--------|-------|
| Body | 15px (DM Sans) | 12pt |
| Heading | text-xl/2xl | Se mantiene proporcional |
| Mono | JetBrains Mono | Se mantiene |
| Background | bg-gray-50 | white |

---

## Reglas

1. **Siempre** ocultar sidebar, navbar y footer al imprimir
2. Body pasa a `12pt` y fondo blanco
3. Contenido principal ocupa 100% sin margenes
4. Usar `print-avoid-break` en cards y tablas compactas
5. Usar `print-break-before` para nuevas secciones de reporte
6. Botones y controles interactivos siempre `no-print`
