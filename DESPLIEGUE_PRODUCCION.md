# 🚀 DESPLIEGUE A PRODUCCIÓN - IAgentek Talent Matcher

## 📋 **ÍNDICE**
1. [Preparación](#preparación)
2. [Backend en Railway](#backend-railway)
3. [Frontend en Hostinger](#frontend-hostinger)
4. [Configuración de Dominios](#dominios)
5. [Verificación Final](#verificación)

---

## 🎯 **ARQUITECTURA DE PRODUCCIÓN**

```
Usuario → tu-dominio.com (Hostinger)
              ↓
         Frontend Angular
              ↓
         api.tu-dominio.com (Railway)
              ↓
         Backend FastAPI
              ↓
         Supabase (Database + Storage)
```

---

## 1️⃣ **PREPARACIÓN** {#preparación}

### ✅ **Lo que YA tienes listo:**
- ✅ Supabase configurado (Base de datos + Storage)
- ✅ Backend funcionando localmente
- ✅ Frontend funcionando localmente
- ✅ OpenAI API Key válida

### 📝 **Lo que necesitas:**
- [ ] Cuenta Railway (gratis o $5/mes)
- [ ] Acceso a Hostinger
- [ ] Tu dominio (opcional pero recomendado)

---

## 2️⃣ **BACKEND EN RAILWAY** {#backend-railway}

### **Paso 1: Crear cuenta en Railway**
1. Ve a [railway.app](https://railway.app)
2. Click en "Start a New Project"
3. Login con GitHub

### **Paso 2: Crear nuevo proyecto**
```bash
# En Railway Dashboard:
1. Click "New Project"
2. Selecciona "Deploy from GitHub repo"
3. Conecta tu repositorio (o usa "Empty Project")
```

### **Paso 3: Subir el Backend**

**Opción A: Desde GitHub (Recomendado)**
```bash
# 1. Crea un repositorio en GitHub
# 2. Sube solo la carpeta backend/
# 3. En Railway, conecta ese repo
```

**Opción B: Railway CLI**
```bash
# Instalar Railway CLI
npm install -g @railway/cli

# Login
railway login

# Dentro de la carpeta backend/
cd backend
railway init
railway up
```

### **Paso 4: Configurar Variables de Entorno en Railway**

En Railway Dashboard → Tu Proyecto → Variables:

```env
# ===== SUPABASE =====
SUPABASE_URL=https://iagenteksupabase.iagentek.com.mx
SUPABASE_KEY=tu_supabase_anon_key_aqui
STORAGE_BUCKET_NAME=TalentMatcher_cvs

# ===== OPENAI =====
OPENAI_API_KEY=sk-proj-YOUR_OPENAI_API_KEY_HERE

# ===== CONFIGURACIÓN =====
ENVIRONMENT=production
ALLOWED_ORIGINS=https://tu-dominio.com,https://www.tu-dominio.com

# ===== RAILWAY =====
PORT=8000
```

### **Paso 5: Configurar el Dockerfile**

Railway detectará automáticamente el `Dockerfile`. Asegúrate de que esté en la raíz de `backend/`:

```dockerfile
FROM python:3.13-slim

WORKDIR /app

# Instalar dependencias
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar código
COPY . .

# Puerto
EXPOSE 8000

# Comando de inicio
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### **Paso 6: Deploy**
```bash
# Railway detectará cambios automáticamente
# O manualmente:
railway up

# Ver logs:
railway logs
```

### **Paso 7: Obtener URL del Backend**
```
Railway te dará una URL como:
https://tu-proyecto.up.railway.app

Guárdala, la necesitarás para el frontend.
```

---

## 3️⃣ **FRONTEND EN HOSTINGER** {#frontend-hostinger}

### **Paso 1: Configurar URL del Backend**

Edita `frontend/src/environments/environment.prod.ts`:

```typescript
export const environment = {
  production: true,
  apiUrl: 'https://tu-proyecto.up.railway.app'  // ← URL de Railway
};
```

### **Paso 2: Construir el Frontend**

```bash
# En la carpeta frontend/
cd frontend

# Build de producción
npm run build -- --configuration production

# Esto crea la carpeta dist/frontend/browser/
```

### **Paso 3: Subir a Hostinger**

#### **Opción A: FTP (Más común)**
```
1. Abre FileZilla o tu cliente FTP
2. Conecta a Hostinger:
   - Host: ftp.tu-dominio.com
   - Usuario: tu_usuario_ftp
   - Password: tu_password_ftp
   
3. Navega a la carpeta public_html/ (o httpdocs/)
4. Sube TODO el contenido de dist/frontend/browser/
   (NO la carpeta browser/, solo su contenido)
```

#### **Opción B: File Manager de Hostinger**
```
1. Login en Hostinger Panel
2. Ve a "File Manager"
3. Abre public_html/
4. Sube TODO el contenido de dist/frontend/browser/
5. Asegúrate de que index.html esté en la raíz
```

### **Paso 4: Configurar .htaccess (Angular Routing)**

Crea un archivo `.htaccess` en `public_html/`:

```apache
<IfModule mod_rewrite.c>
  RewriteEngine On
  RewriteBase /
  RewriteRule ^index\.html$ - [L]
  RewriteCond %{REQUEST_FILENAME} !-f
  RewriteCond %{REQUEST_FILENAME} !-d
  RewriteRule . /index.html [L]
</IfModule>

# Habilitar CORS si es necesario
<IfModule mod_headers.c>
  Header set Access-Control-Allow-Origin "*"
</IfModule>

# Comprimir archivos
<IfModule mod_deflate.c>
  AddOutputFilterByType DEFLATE text/html text/plain text/xml text/css text/javascript application/javascript application/json
</IfModule>

# Cache para archivos estáticos
<IfModule mod_expires.c>
  ExpiresActive On
  ExpiresByType image/jpg "access plus 1 year"
  ExpiresByType image/jpeg "access plus 1 year"
  ExpiresByType image/gif "access plus 1 year"
  ExpiresByType image/png "access plus 1 year"
  ExpiresByType text/css "access plus 1 month"
  ExpiresByType application/javascript "access plus 1 month"
</IfModule>
```

---

## 4️⃣ **CONFIGURACIÓN DE DOMINIOS** {#dominios}

### **Opción A: Usar tu dominio de Hostinger**

#### **Frontend:**
```
https://tu-dominio.com
→ Apunta a Hostinger (ya configurado)
```

#### **Backend (Subdominio):**
```
1. En Hostinger DNS Management:
   - Tipo: CNAME
   - Nombre: api
   - Valor: tu-proyecto.up.railway.app
   - TTL: 3600

2. En Railway → Settings → Domains:
   - Add Custom Domain: api.tu-dominio.com
```

Resultado:
```
Frontend: https://tu-dominio.com
Backend:  https://api.tu-dominio.com
```

### **Opción B: Usar solo URLs generadas**
```
Frontend: https://tu-dominio.com (Hostinger)
Backend:  https://tu-proyecto.up.railway.app (Railway)
```

---

## 5️⃣ **VERIFICACIÓN FINAL** {#verificación}

### ✅ **Checklist de Producción:**

#### **Backend (Railway):**
```bash
# 1. Verificar que el backend esté corriendo
curl https://tu-proyecto.up.railway.app/

# Deberías ver: {"message": "IAgentek Talent Matcher API"}

# 2. Verificar CORS
curl -H "Origin: https://tu-dominio.com" \
     -H "Access-Control-Request-Method: POST" \
     -X OPTIONS \
     https://tu-proyecto.up.railway.app/match
```

#### **Frontend (Hostinger):**
```
1. Abre https://tu-dominio.com
2. Deberías ver la interfaz de IAgentek Talent Matcher
3. Sube un CV de prueba
4. Verifica que el análisis funcione
5. Abre F12 → Network → Verifica las llamadas al backend
```

#### **Supabase:**
```
1. Login en Supabase Dashboard
2. Ve a Table Editor
3. Verifica que se guarden:
   - talentmatcher_cvs
   - talentmatcher_vacantes
   - talentmatcher_matches
```

---

## 🔧 **TROUBLESHOOTING**

### **Error: CORS blocked**
```typescript
// En backend/app/main.py, verifica:
origins = [
    "https://tu-dominio.com",
    "https://www.tu-dominio.com",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,  # ← Debe incluir tu dominio de producción
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### **Error: 404 en rutas de Angular**
```
Causa: Falta .htaccess o está mal configurado
Solución: Sube el .htaccess como se indicó arriba
```

### **Error: Backend no responde**
```bash
# Ver logs de Railway:
railway logs --tail 100

# Verificar variables de entorno:
railway variables
```

### **Error: OpenAI API Key inválida**
```
Causa: Variable de entorno mal configurada en Railway
Solución: Railway Dashboard → Variables → Verificar OPENAI_API_KEY
```

---

## 📊 **COSTOS ESTIMADOS**

```
Hostinger:        $2-10/mes (ya lo tienes)
Railway:          $5/mes (Hobby Plan) o GRATIS (500 hrs/mes)
Supabase:         GRATIS (hasta cierto uso)
OpenAI API:       ~$2-5/mes (depende del uso)

TOTAL:            $7-20/mes
```

---

## 🚀 **OPTIMIZACIONES OPCIONALES**

### **1. CDN para el Frontend**
```
Cloudflare (Gratis):
1. Registra tu dominio en Cloudflare
2. Activa CDN
3. Configura cache
```

### **2. HTTPS Automático**
```
Railway: HTTPS incluido automáticamente
Hostinger: HTTPS incluido (Let's Encrypt)
```

### **3. Monitoring**
```
Railway: Logs incluidos
Sentry: Monitoreo de errores (opcional)
```

---

## 📝 **COMANDOS RÁPIDOS**

```bash
# ===== FRONTEND =====
cd frontend
npm run build -- --configuration production

# ===== BACKEND (Railway CLI) =====
cd backend
railway login
railway init
railway up
railway logs

# ===== VARIABLES EN RAILWAY =====
railway variables set OPENAI_API_KEY=sk-proj-YOUR_OPENAI_API_KEY_HERE...
railway variables set SUPABASE_URL=https://...
railway variables set ALLOWED_ORIGINS=https://tu-dominio.com

# ===== REDEPLOY =====
# Cambios en código:
git push  # Railway detecta automáticamente

# O manualmente:
railway up
```

---

## 🎉 **¡LISTO PARA PRODUCCIÓN!**

Tu aplicación estará disponible en:
- **Frontend:** `https://tu-dominio.com`
- **Backend:** `https://tu-proyecto.up.railway.app` (o `api.tu-dominio.com`)
- **Database:** Supabase (ya configurado)

**¡Felicidades! Tu proyecto está en producción.** 🚀✨

