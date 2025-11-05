# 🚀 SUBIR FRONTEND A HOSTINGER - PASO A PASO

**Dominio:** talentmatcher.iagentek.com.mx  
**Backend:** api.talentmatcher.iagentek.com.mx

---

## ✅ **ARCHIVOS LISTOS PARA SUBIR**

```
✓ Build completado exitosamente
✓ Archivos en: frontend\dist\frontend\browser\
✓ .htaccess configurado
✓ environment.prod.ts actualizado
```

**Archivos generados:**
```
frontend\dist\frontend\browser\
├── favicon.ico
├── index.html (23 KB)
├── main-M7R42UYM.js (300 KB)
├── polyfills-B6TNHZQ6.js (34 KB)
└── styles-PNPXICCC.css (237 KB)
```

---

## 📋 **OPCIÓN 1: ADMINISTRADOR DE ARCHIVOS DE HOSTINGER** (Más Fácil)

### **Paso 1: Acceder al Panel de Hostinger**

1. Abre tu navegador y ve a:
   ```
   https://hpanel.hostinger.com/
   ```

2. Login con tu cuenta

3. En el dashboard, busca tu dominio:
   ```
   talentmatcher.iagentek.com.mx
   ```

4. Click en **"Administrador de archivos"** (icono de carpeta morada)

---

### **Paso 2: Limpiar public_html**

1. En el Administrador de archivos, navega a:
   ```
   /public_html/
   ```

2. **IMPORTANTE:** Si ya hay archivos, haz un backup primero:
   - Selecciona todo
   - Click derecho → "Comprimir"
   - Descarga el .zip como backup

3. Elimina TODOS los archivos existentes en `/public_html/`
   - Selecciona todo (Ctrl+A)
   - Click en "Eliminar"
   - Confirma

4. La carpeta `/public_html/` debe quedar **VACÍA**

---

### **Paso 3: Subir archivos del build**

1. En el Administrador de archivos, estando en `/public_html/`:

2. Click en **"Cargar archivos"** (botón arriba a la derecha)

3. En la ventana de carga:
   
   **A) Primero, sube los archivos JS y CSS:**
   ```
   Navega en tu PC a:
   C:\Users\azull\OneDrive\Desktop\IAGENTEK TALENT MATCHER\frontend\dist\frontend\browser\
   
   Selecciona y arrastra/sube:
   ✓ main-M7R42UYM.js
   ✓ polyfills-B6TNHZQ6.js
   ✓ styles-PNPXICCC.css
   ✓ favicon.ico
   ✓ index.html
   ```

4. Espera a que termine la carga (barra de progreso al 100%)

---

### **Paso 4: Subir el .htaccess**

1. En tu PC, navega a:
   ```
   C:\Users\azull\OneDrive\Desktop\IAGENTEK TALENT MATCHER\frontend\
   ```

2. Busca el archivo: `.htaccess`
   
   **💡 Nota:** En Windows, los archivos que empiezan con punto (.) pueden estar ocultos.
   Si no lo ves:
   - En el explorador → Ver → Elementos ocultos ✓

3. En el Administrador de archivos de Hostinger:
   - Click en "Cargar archivos"
   - Selecciona `.htaccess`
   - Súbelo a `/public_html/`

---

### **Paso 5: Verificar estructura final**

En `/public_html/` deberías tener:

```
public_html/
├── .htaccess          ← ¡CRÍTICO!
├── favicon.ico
├── index.html
├── main-M7R42UYM.js
├── polyfills-B6TNHZQ6.js
└── styles-PNPXICCC.css
```

**✅ Verifica que:**
- `.htaccess` esté presente (si no lo ves, activa "Mostrar archivos ocultos" en el panel)
- Todos los archivos .js, .css estén subidos
- `index.html` esté presente

---

## 📋 **OPCIÓN 2: FTP CON FILEZILLA** (Alternativa)

### **Paso 1: Obtener credenciales FTP**

1. En el panel de Hostinger, ve a:
   ```
   Sitios web → talentmatcher.iagentek.com.mx → FTP
   ```

2. Anota las credenciales:
   ```
   Host: ftp.talentmatcher.iagentek.com.mx
   Usuario: tu_usuario_ftp
   Contraseña: tu_password_ftp
   Puerto: 21
   ```

---

### **Paso 2: Conectar con FileZilla**

1. Abre FileZilla

2. En la barra superior:
   ```
   Host: ftp.talentmatcher.iagentek.com.mx
   Usuario: [tu_usuario]
   Contraseña: [tu_password]
   Puerto: 21
   ```

3. Click en **"Conexión rápida"**

4. Acepta el certificado si pregunta

---

### **Paso 3: Limpiar y subir**

1. **Lado derecho (servidor):** Navega a `/public_html/`

2. **Elimina todo** lo que haya en `/public_html/`
   - Selecciona todo
   - Click derecho → Eliminar

3. **Lado izquierdo (tu PC):** Navega a:
   ```
   C:\Users\azull\OneDrive\Desktop\IAGENTEK TALENT MATCHER\frontend\dist\frontend\browser\
   ```

4. **Arrastra TODO el contenido** del lado izquierdo al derecho:
   - `index.html`
   - `main-M7R42UYM.js`
   - `polyfills-B6TNHZQ6.js`
   - `styles-PNPXICCC.css`
   - `favicon.ico`

5. **IMPORTANTE:** Sube también `.htaccess` desde:
   ```
   C:\Users\azull\OneDrive\Desktop\IAGENTEK TALENT MATCHER\frontend\.htaccess
   ```
   Arrástralo a `/public_html/`

---

## 🔍 **VERIFICACIONES**

### **Verificación 1: Archivos en Hostinger**

En el Administrador de archivos o FileZilla, verifica:

```
/public_html/
  ✓ .htaccess (15-20 KB)
  ✓ index.html (23 KB)
  ✓ favicon.ico (15 KB)
  ✓ main-M7R42UYM.js (300 KB)
  ✓ polyfills-B6TNHZQ6.js (34 KB)
  ✓ styles-PNPXICCC.css (237 KB)
```

**⚠️ CRÍTICO:** El archivo `.htaccess` DEBE estar presente.

---

### **Verificación 2: Probar el sitio**

1. Abre tu navegador (Chrome/Edge)

2. Ve a:
   ```
   https://talentmatcher.iagentek.com.mx/
   ```

3. Deberías ver:
   - ✅ La interfaz de IAgentek Talent Matcher
   - ✅ Header con logo y navegación
   - ✅ Formularios para CV y Vacante
   - ✅ Diseño premium (dorado/azul oscuro)
   - ✅ Footer con tecnologías
   - ✅ Botón de ayuda flotante

4. **Presiona F12** (DevTools):
   - Ve a la pestaña "Console"
   - NO debería haber errores 404 de archivos faltantes
   - Si hay errores, verifica que todos los archivos estén subidos

---

### **Verificación 3: Probar navegación**

1. En tu sitio, intenta navegar a una ruta inexistente:
   ```
   https://talentmatcher.iagentek.com.mx/algo-que-no-existe
   ```

2. **Si `.htaccess` funciona correctamente:**
   - Deberías ver tu página principal (no un error 404)
   - Angular Router manejará la ruta

3. **Si ves "404 Not Found":**
   - El `.htaccess` NO está funcionando
   - Verifica que esté subido
   - Verifica permisos (debe ser 644)

---

## 🔧 **TROUBLESHOOTING**

### ❌ **Error: "404 Not Found" en la página principal**

**Causa:** No se subieron los archivos o están en la carpeta incorrecta

**Solución:**
```
1. Verifica que los archivos estén en /public_html/
2. NO deben estar en /public_html/browser/ ni en subcarpetas
3. Los archivos deben estar directamente en /public_html/
```

---

### ❌ **Error: "404 Not Found" al navegar (pero la home sí carga)**

**Causa:** El `.htaccess` no está presente o no funciona

**Solución:**
```
1. Verifica que .htaccess esté en /public_html/
2. Verifica permisos del archivo (debe ser 644)
3. En Hostinger, ve a: Sitios web → Configuración avanzada
   - Asegúrate de que mod_rewrite esté habilitado
```

---

### ❌ **Error: Página carga pero sin estilos (todo blanco/negro)**

**Causa:** No se cargó el archivo CSS

**Solución:**
```
1. Verifica que styles-PNPXICCC.css esté en /public_html/
2. En el navegador, presiona F12 → Network
3. Recarga la página (Ctrl+F5)
4. Busca si styles-PNPXICCC.css da error 404
5. Si da error, sube de nuevo el archivo CSS
```

---

### ❌ **Error: "Mixed Content" en la consola**

**Causa:** El sitio intenta hacer peticiones HTTP en vez de HTTPS

**Solución:**
```
Esto no debería pasar porque configuramos:
apiUrl: 'https://api.talentmatcher.iagentek.com.mx'

Si ocurre:
1. Verifica environment.prod.ts tenga https:// (no http://)
2. Recompila: npm run build
3. Vuelve a subir los archivos
```

---

### ❌ **Error: CORS al hacer peticiones al backend**

**Causa:** El backend no permite peticiones desde tu dominio

**Solución:**
```
Esto lo arreglaremos en el siguiente paso (backend)
El backend debe tener en sus variables de entorno:
ALLOWED_ORIGINS=https://talentmatcher.iagentek.com.mx
```

---

## 📊 **CHECKLIST FINAL**

Marca cuando hayas completado cada paso:

```
PREPARACIÓN:
- [✓] Build completado (npm run build)
- [✓] Archivos en frontend\dist\frontend\browser\
- [✓] .htaccess disponible en frontend\

SUBIDA:
- [ ] Login en Hostinger
- [ ] Acceso a Administrador de archivos
- [ ] Backup de archivos antiguos (si existían)
- [ ] /public_html/ limpiado
- [ ] Archivos JS/CSS subidos
- [ ] index.html subido
- [ ] favicon.ico subido
- [ ] .htaccess subido

VERIFICACIONES:
- [ ] Todos los archivos visibles en /public_html/
- [ ] .htaccess presente y visible
- [ ] Sitio carga en https://talentmatcher.iagentek.com.mx/
- [ ] No hay errores en la consola (F12)
- [ ] Diseño se ve correctamente
- [ ] Navegación funciona (Angular Router)
```

---

## 🎉 **¡FRONTEND DESPLEGADO!**

Si completaste todos los pasos y las verificaciones pasan:

```
╔═══════════════════════════════════════════════════╗
║                                                   ║
║  ✅ FRONTEND EN PRODUCCIÓN                       ║
║                                                   ║
║  🌐 URL: https://talentmatcher.iagentek.com.mx   ║
║                                                   ║
║  📱 Responsive: ✓                                ║
║  🔒 HTTPS: ✓                                     ║
║  🎨 Diseño Premium: ✓                            ║
║  ⚡ Optimizado: ✓                                ║
║                                                   ║
╚═══════════════════════════════════════════════════╝
```

---

## 📞 **SIGUIENTE PASO:**

Ahora que el frontend está listo, el siguiente paso es:

```
🎯 DESPLEGAR EL BACKEND EN TU VPS CON PORTAINER

Backend URL: https://api.talentmatcher.iagentek.com.mx

Esto lo haremos en el siguiente paso.
```

---

## 💡 **TIPS IMPORTANTES:**

### **Actualizaciones futuras:**
```
Cuando hagas cambios en el código:

1. cd frontend
2. npm run build
3. Sube los nuevos archivos a /public_html/
4. Sobreescribe los archivos antiguos
5. Limpia la caché del navegador (Ctrl+Shift+R)
```

### **Caché del navegador:**
```
Si haces cambios pero no los ves:
1. Presiona Ctrl+Shift+R (recarga forzada)
2. O limpia la caché en: F12 → Network → Disable cache ✓
```

### **Verificar desde otros dispositivos:**
```
Prueba tu sitio desde:
- Móvil (diseño responsive)
- Tablet
- Otra PC
- Modo incógnito (para evitar caché)
```

---

**¡Felicidades por llegar hasta aquí!** 🎉

El frontend está listo en producción. Ahora vamos con el backend.

---

**Desarrollado por Samael Hernández**  
Con despliegue profesional en Hostinger ✨

