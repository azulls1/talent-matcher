# ✅ CHECKLIST DE DESPLIEGUE - IAgentek Talent Matcher

## 📋 **PROGRESO GENERAL**

```
[ ] Preparación
[ ] Backend en Railway
[ ] Frontend en Hostinger
[ ] Verificación Final
```

---

## 🎯 **FASE 1: PREPARACIÓN**

### ✅ Verificar que tienes:
- [ ] Cuenta en Railway (https://railway.app)
- [ ] Acceso a Hostinger (FTP o File Manager)
- [ ] Supabase configurado
- [ ] OpenAI API Key válida
- [ ] NodeJS instalado
- [ ] Python 3.13 instalado

### ✅ Archivos actualizados:
- [ ] `frontend/src/environments/environment.prod.ts` (URL del backend)
- [ ] `backend/.env` (todas las credenciales)

---

## 🚂 **FASE 2: BACKEND EN RAILWAY**

### Paso 1: Crear Proyecto
- [ ] Abre https://railway.app
- [ ] Click en "New Project"
- [ ] Login con GitHub (o email)

### Paso 2: Deploy Backend
- [ ] Selecciona "Deploy from GitHub" o "Empty Project"
- [ ] Conecta tu repositorio (o sube `backend/`)
- [ ] Espera a que Railway detecte el `Dockerfile`

### Paso 3: Configurar Variables de Entorno

Copia cada variable en Railway Dashboard → Variables:

```
Variable                    | Valor                                      | ✓
========================================================================================
SUPABASE_URL               | https://iagenteksupabase.iagentek.com.mx   | [ ]
SUPABASE_KEY               | tu_supabase_anon_key_aqui                  | [ ]
STORAGE_BUCKET_NAME        | TalentMatcher_cvs                          | [ ]
OPENAI_API_KEY             | sk-proj-YOUR_OPENAI_API_KEY_HERE...                                | [ ]
ENVIRONMENT                | production                                 | [ ]
ALLOWED_ORIGINS            | https://tu-dominio.com                     | [ ]
```

⚠️ **IMPORTANTE**: Railway configura `PORT` automáticamente, NO lo agregues manualmente.

### Paso 4: Verificar Deploy
- [ ] Deployment Status: "Success" (verde)
- [ ] Logs sin errores: `railway logs`
- [ ] URL generada visible

### Paso 5: Copiar URL del Backend
```
URL: https://_____________________________.up.railway.app

✏️ Anota esta URL, la necesitarás para el frontend
```

### Paso 6: Probar Backend
```bash
# Reemplaza con tu URL real
curl https://tu-proyecto.up.railway.app/

# Deberías ver: {"message": "IAgentek Talent Matcher API"}
```

- [ ] Backend responde correctamente
- [ ] Health check exitoso

---

## 🌐 **FASE 3: FRONTEND EN HOSTINGER**

### Paso 1: Actualizar URL del Backend

Edita: `frontend/src/environments/environment.prod.ts`

```typescript
export const environment = {
  production: true,
  apiUrl: 'https://tu-proyecto.up.railway.app'  // ← Tu URL de Railway
};
```

- [ ] URL del backend actualizada

### Paso 2: Build del Frontend

```bash
# En la raíz del proyecto
.\deploy.ps1

# O manualmente:
cd frontend
npm run build -- --configuration production
```

- [ ] Build completado sin errores
- [ ] Carpeta `deploy-hostinger\` creada (o `dist/frontend/browser/`)

### Paso 3: Verificar Archivos a Subir

Archivos que deben estar en `deploy-hostinger\` (o `dist/frontend/browser/`):

```
deploy-hostinger\
  ├── .htaccess          ✓ [ ]
  ├── index.html         ✓ [ ]
  ├── main-*.js          ✓ [ ]
  ├── polyfills-*.js     ✓ [ ]
  ├── styles-*.css       ✓ [ ]
  ├── assets\            ✓ [ ]
  └── ...
```

### Paso 4: Subir a Hostinger

#### Opción A: FTP (FileZilla)
```
1. Abre FileZilla
2. Host: ftp.tu-dominio.com
3. Usuario: tu_usuario_ftp
4. Password: tu_password_ftp
5. Conectar
6. Navega a: /public_html/
7. Sube TODO el contenido de deploy-hostinger\
   (solo el contenido, NO la carpeta)
```

#### Opción B: File Manager
```
1. Login en Hostinger Panel
2. File Manager
3. public_html/
4. Upload Files
5. Selecciona todo de deploy-hostinger\
6. Upload
```

### Paso 5: Verificar estructura en Hostinger

En `public_html/` debe verse así:

```
public_html/
  ├── .htaccess          ✓ [ ]
  ├── index.html         ✓ [ ]
  ├── main-*.js          ✓ [ ]
  ├── polyfills-*.js     ✓ [ ]
  ├── styles-*.css       ✓ [ ]
  ├── assets/            ✓ [ ]
  └── ...
```

- [ ] `.htaccess` está en la raíz
- [ ] `index.html` está en la raíz
- [ ] Todos los archivos subidos

---

## 🔍 **FASE 4: VERIFICACIÓN FINAL**

### Backend (Railway)

```bash
# Test 1: Health Check
curl https://tu-proyecto.up.railway.app/

# Test 2: CORS
curl -H "Origin: https://tu-dominio.com" \
     -H "Access-Control-Request-Method: POST" \
     -X OPTIONS \
     https://tu-proyecto.up.railway.app/match
```

- [ ] Backend responde (Test 1)
- [ ] CORS configurado correctamente (Test 2)
- [ ] Logs sin errores: `railway logs`

### Frontend (Hostinger)

Abre tu navegador:

```
1. Ve a: https://tu-dominio.com
2. Presiona F12 (DevTools)
3. Ve a la pestaña Console
4. Actualiza la página (F5)
```

- [ ] Página carga correctamente
- [ ] No hay errores 404 en Console
- [ ] No hay errores CORS en Console
- [ ] No hay errores de red en Network tab

### Test Funcional Completo

```
1. Abre: https://tu-dominio.com
2. Sube un CV de prueba (PDF)
3. Ingresa una descripción de vacante
4. Click en "Analizar Afinidad"
5. Espera ~15-20 segundos
6. Verifica los resultados
```

- [ ] Interfaz carga correctamente
- [ ] Drag & drop funciona
- [ ] Análisis se ejecuta sin errores
- [ ] Score y resultados se muestran
- [ ] Perfil del candidato visible
- [ ] Resumen ejecutivo generado

### Base de Datos (Supabase)

```
1. Login en Supabase Dashboard
2. Table Editor
3. Verifica que haya datos nuevos en:
   - talentmatcher_cvs
   - talentmatcher_vacantes
   - talentmatcher_matches
```

- [ ] Datos se guardan en `talentmatcher_cvs`
- [ ] Datos se guardan en `talentmatcher_vacantes`
- [ ] Datos se guardan en `talentmatcher_matches`

---

## 🎉 **DESPLIEGUE COMPLETADO**

### ✅ URLs Finales:

```
Frontend:  https://_________________________
Backend:   https://_________________________
Database:  https://iagenteksupabase.iagentek.com.mx
```

### 📊 **Métricas de Éxito:**

- [ ] Frontend carga en < 3 segundos
- [ ] Backend responde en < 1 segundo
- [ ] Análisis completa en < 20 segundos
- [ ] Score se calcula correctamente
- [ ] Datos se guardan en Supabase

---

## 🔧 **TROUBLESHOOTING**

### ❌ Error: CORS blocked
```
Causa: ALLOWED_ORIGINS mal configurado
Solución:
  1. Railway → Variables
  2. ALLOWED_ORIGINS = https://tu-dominio.com
  3. Redeploy
```
- [ ] Verificado y solucionado

### ❌ Error: 404 en rutas de Angular
```
Causa: .htaccess falta o mal configurado
Solución:
  1. Verifica que .htaccess esté en public_html/
  2. Contenido debe ser el de frontend/.htaccess
```
- [ ] Verificado y solucionado

### ❌ Error: Backend no responde
```
Causa: Variables de entorno incorrectas
Solución:
  1. Railway logs: railway logs
  2. Verifica variables en Railway Dashboard
  3. Redeploy
```
- [ ] Verificado y solucionado

### ❌ Error: OpenAI API error
```
Causa: API Key inválida o sin créditos
Solución:
  1. Verifica en platform.openai.com
  2. Actualiza OPENAI_API_KEY en Railway
  3. Redeploy
```
- [ ] Verificado y solucionado

---

## 📞 **SOPORTE**

Si algo no funciona:

1. **Revisa logs del backend:**
   ```bash
   railway logs --tail 100
   ```

2. **Revisa Console del navegador:**
   - F12 → Console
   - F12 → Network

3. **Consulta la documentación completa:**
   - `DESPLIEGUE_PRODUCCION.md`
   - `DESPLIEGUE_RAPIDO.txt`

---

## 🏆 **PROYECTO EN PRODUCCIÓN**

### ✅ **Características Live:**
- [x] GPT-4o Vision (análisis de imágenes)
- [x] Fuzzy Matching + TF-IDF
- [x] Taxonomy masiva (1000+ términos)
- [x] URL Enrichment (GitHub + Portfolio)
- [x] Resumen ejecutivo con IA
- [x] Frontend premium 2025
- [x] Persistencia completa en Supabase
- [x] Universal para cualquier industria

### 🎊 **¡FELICIDADES!**

Tu aplicación está ahora disponible para el mundo. 🚀✨

```
┌─────────────────────────────────────────┐
│                                         │
│    🎉 PROYECTO 100% COMPLETO 🎉        │
│                                         │
│     IAgentek Talent Matcher             │
│     Powered by AI + Cloud               │
│                                         │
└─────────────────────────────────────────┘
```

