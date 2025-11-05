# 🚀 SUBIR A HOSTINGER - INSTRUCCIONES SIMPLES

**¡TODO EN UN SOLO LUGAR!** 📦

---

## ✅ **ARCHIVOS LISTOS PARA SUBIR**

### **Ubicación única:**
```
frontend\dist\frontend\browser\
```

### **Archivos (6 totales - 613 KB):**
```
✓ .htaccess               (3.5 KB)  ← CRÍTICO para Angular Router
✓ favicon.ico            (15 KB)
✓ index.html             (23 KB)
✓ main-M7R42UYM.js      (300 KB)
✓ polyfills-B6TNHZQ6.js  (34 KB)
✓ styles-PNPXICCC.css   (237 KB)
```

**💡 Nota:** El `.htaccess` ahora se copia automáticamente al build.

---

## 📋 **OPCIÓN 1: ADMINISTRADOR DE ARCHIVOS** (Recomendado)

### **Paso 1: Login en Hostinger**
```
1. Abre: https://hpanel.hostinger.com/
2. Login con tu cuenta
3. Busca: talentmatcher.iagentek.com.mx
4. Click: "Administrador de archivos" (icono carpeta morada)
```

### **Paso 2: Limpiar /public_html/**
```
1. Ve a: /public_html/
2. Si hay archivos:
   - Selecciona todo (Ctrl+A)
   - Click derecho → Comprimir (para backup)
   - Descarga el .zip
3. Elimina TODO de /public_html/
```

### **Paso 3: Subir archivos**
```
1. Click: "Cargar archivos"
2. Navega en tu PC a:
   C:\Users\azull\OneDrive\Desktop\IAGENTEK TALENT MATCHER\frontend\dist\frontend\browser\
3. Selecciona TODO (Ctrl+A)
4. Sube los 6 archivos
5. Espera a que termine (1-2 minutos)
```

### **Paso 4: Verificar**
```
En /public_html/ debe haber EXACTAMENTE:
✓ .htaccess
✓ favicon.ico
✓ index.html
✓ main-M7R42UYM.js
✓ polyfills-B6TNHZQ6.js
✓ styles-PNPXICCC.css

⚠️ Si no ves .htaccess:
   → Click en "Mostrar archivos ocultos"
```

---

## 📋 **OPCIÓN 2: FILEZILLA**

### **Paso 1: Obtener credenciales FTP**
```
En Hostinger:
1. Sitios web → talentmatcher.iagentek.com.mx
2. FTP Accounts
3. Anota:
   - Host: ftp.talentmatcher.iagentek.com.mx
   - Usuario: [tu_usuario]
   - Password: [tu_password]
   - Puerto: 21
```

### **Paso 2: Conectar y subir**
```
1. Abre FileZilla
2. Conecta con las credenciales
3. Lado izquierdo (tu PC):
   → frontend\dist\frontend\browser\
4. Lado derecho (servidor):
   → /public_html/
   → Elimina todo primero
5. Arrastra los 6 archivos del izquierdo al derecho
6. Espera a que termine
```

---

## 🔍 **VERIFICACIONES**

### **1. Archivos subidos correctamente**
```
/public_html/ contiene:
✅ Los 6 archivos
✅ .htaccess visible (activa "archivos ocultos" si no lo ves)
✅ Sin carpetas adicionales
✅ Sin archivos antiguos
```

### **2. Sitio carga correctamente**
```
Abre: https://talentmatcher.iagentek.com.mx/

Debes ver:
✅ Interfaz de IAgentek Talent Matcher
✅ Diseño premium (dorado/azul oscuro)
✅ Header con logo
✅ Formularios visibles
✅ Footer con tecnologías
✅ Sin errores en F12 Console
```

### **3. Angular Router funciona**
```
Prueba: https://talentmatcher.iagentek.com.mx/ruta-inexistente

Si .htaccess funciona:
✅ Redirige a tu app (Angular maneja la ruta)

Si NO funciona:
❌ Error 404
→ .htaccess no está o no tiene permisos correctos
→ Verifica permisos: 644
```

---

## 🔧 **TROUBLESHOOTING**

### **❌ No veo el .htaccess en Hostinger**
```
Solución:
1. En Administrador de archivos
2. Click en "Configuración" (⚙️)
3. Activa: "Mostrar archivos ocultos"
4. Recarga la página
```

### **❌ Error 404 en rutas (pero home sí carga)**
```
Causa: .htaccess no funciona
Solución:
1. Verifica que .htaccess esté en /public_html/
2. Click derecho en .htaccess → Permisos
3. Cambia a: 644
4. Guarda
```

### **❌ Página sin estilos (todo blanco)**
```
Causa: CSS no se cargó
Solución:
1. F12 → Network
2. Recarga (Ctrl+F5)
3. Busca si styles-*.css da error 404
4. Si falta, sube de nuevo el archivo CSS
```

### **❌ CORS bloqueado al analizar CV**
```
Causa: Backend no configurado (siguiente paso)
Solución:
Esto es normal por ahora.
Lo resolveremos al desplegar el backend.
```

---

## 📊 **CHECKLIST FINAL**

```
PREPARACIÓN:
✅ Build completado (npm run build)
✅ 6 archivos en browser/

HOSTINGER:
⬜ Login exitoso
⬜ /public_html/ limpiado
⬜ 6 archivos subidos
⬜ .htaccess presente

VERIFICACIÓN:
⬜ Sitio carga
⬜ Diseño correcto
⬜ Sin errores 404
⬜ Angular Router funciona
```

---

## 🎉 **¡LISTO!**

```
╔═══════════════════════════════════════════════════╗
║                                                   ║
║  🌐 Frontend en producción:                      ║
║     https://talentmatcher.iagentek.com.mx        ║
║                                                   ║
║  ✅ Archivos subidos                             ║
║  ✅ .htaccess configurado                        ║
║  ✅ HTTPS habilitado                             ║
║  ✅ Listo para conectar backend                  ║
║                                                   ║
╚═══════════════════════════════════════════════════╝
```

---

## 📞 **SIGUIENTE PASO**

Una vez que el frontend esté funcionando en Hostinger:

```
🎯 DESPLEGAR BACKEND EN VPS CON PORTAINER
   → api.talentmatcher.iagentek.com.mx
```

---

## 💡 **MEJORA APLICADA**

**Antes:**
- Archivos en 2 lugares diferentes
- .htaccess en `frontend/`
- Build en `frontend/dist/frontend/browser/`
- Tenías que copiar manualmente

**Ahora:**
- TODO en `frontend/dist/frontend/browser/`
- `npm run build` copia automáticamente .htaccess
- ¡Mucho más simple!

---

**Desarrollado por Samael Hernández**  
Con configuración optimizada y deployment simplificado ✨

