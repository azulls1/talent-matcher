# 🚀 DESPLIEGUE EN VPS CON PORTAINER - PASO A PASO

---

## 🎯 **ARQUITECTURA FINAL**

```
Usuario → iagentek.com.mx (Hostinger DNS)
            ↓
       [Tu Dominio]
            ↓
    ┌───────────────────┐
    │   HOSTINGER       │ ← Frontend (archivos estáticos)
    │   iagentek.com.mx │
    └───────────────────┘
            ↓ API calls
    ┌───────────────────┐
    │   TU VPS          │
    │   + Portainer     │
    │   + Traefik       │ ← Backend (Docker)
    │                   │
    │   api.iagentek... │
    └───────────────────┘
            ↓
    ┌───────────────────┐
    │   SUPABASE        │ ← Database + Storage
    └───────────────────┘
```

---

## 📋 **REQUISITOS PREVIOS**

```
✅ VPS con Docker instalado
✅ Portainer funcionando
✅ Traefik funcionando (ya lo tienes)
✅ Dominio: iagentek.com.mx
✅ Subdominio: api.iagentek.com.mx
✅ Cuenta Supabase configurada
✅ API Key de OpenAI
```

---

## 1️⃣ **PREPARAR DNS (HOSTINGER)**

### **Paso 1.1: Configurar Dominio Principal**

```
1. Login en Hostinger Panel
2. Ve a: Dominios → iagentek.com.mx → DNS
3. Agrega/verifica:

   Tipo: A
   Nombre: @
   Valor: [IP_DE_TU_VPS]
   TTL: 3600

   Tipo: A
   Nombre: www
   Valor: [IP_DE_TU_VPS]
   TTL: 3600
```

### **Paso 1.2: Configurar Subdominio para Backend**

```
4. Agrega:

   Tipo: A
   Nombre: api
   Valor: [IP_DE_TU_VPS]
   TTL: 3600
```

### **Resultado:**
```
✅ iagentek.com.mx → IP_VPS (Frontend en Hostinger)
✅ www.iagentek.com.mx → IP_VPS (Frontend en Hostinger)
✅ api.iagentek.com.mx → IP_VPS (Backend en VPS)
```

---

## 2️⃣ **PREPARAR FRONTEND PARA PRODUCCIÓN**

### **Paso 2.1: Actualizar URL del Backend**

Edita: `frontend/src/environments/environment.prod.ts`

```typescript
export const environment = {
  production: true,
  apiUrl: 'https://api.iagentek.com.mx'  // ← Tu subdominio
};
```

### **Paso 2.2: Build del Frontend**

```bash
cd frontend
npm run build -- --configuration production
```

Esto genera: `frontend/dist/frontend/browser/`

### **Paso 2.3: Subir a Hostinger**

**Via FTP (FileZilla):**
```
1. Conecta a: ftp.iagentek.com.mx
2. Usuario: tu_usuario_ftp
3. Password: tu_password_ftp
4. Ve a: /public_html/
5. Sube TODO el contenido de: dist/frontend/browser/
   (solo el contenido, NO la carpeta browser/)
6. Asegúrate de subir también: frontend/.htaccess
```

**Estructura en public_html/:**
```
public_html/
├── .htaccess          ← IMPORTANTE
├── index.html
├── main-*.js
├── polyfills-*.js
├── styles-*.css
└── assets/
```

---

## 3️⃣ **PREPARAR BACKEND PARA VPS**

### **Paso 3.1: Preparar Archivos**

En tu PC, crea una carpeta temporal:

```bash
# En la raíz del proyecto
mkdir deploy-vps
```

Copia estos archivos a `deploy-vps/`:
```
deploy-vps/
├── backend/              ← Carpeta completa
│   ├── app/
│   ├── database/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── ...
├── docker-compose.yml    ← Archivo en la raíz del proyecto
└── .env.production       ← Crear este archivo (ver abajo)
```

### **Paso 3.2: Crear .env.production**

Crea: `deploy-vps/.env.production`

```env
# ===================================================================
# VARIABLES DE ENTORNO - PRODUCCIÓN
# ===================================================================

# ===== Supabase =====
SUPABASE_URL=https://iagenteksupabase.iagentek.com.mx
SUPABASE_ANON_KEY=tu_supabase_anon_key_aqui_muy_larga
SUPABASE_SERVICE_KEY=tu_supabase_service_key_aqui_muy_larga
DATABASE_URL=postgresql://postgres:[PASSWORD]@db.iagenteksupabase.iagentek.com.mx:5432/postgres
STORAGE_BUCKET_NAME=TalentMatcher_cvs

# ===== OpenAI =====
OPENAI_API_KEY=sk-proj-YOUR_OPENAI_API_KEY_HERE

# ===== Configuración =====
ALLOWED_ORIGINS=https://iagentek.com.mx,https://www.iagentek.com.mx

# ===================================================================
# IMPORTANTE:
# - Reemplaza todos los valores "tu_..." con tus credenciales reales
# - Obtén las claves desde:
#   • Supabase: Dashboard → Settings → API
#   • OpenAI: platform.openai.com/api-keys
# ===================================================================
```

### **Paso 3.3: Comprimir Todo**

```bash
# En Windows (PowerShell):
Compress-Archive -Path deploy-vps\* -DestinationPath iagentek-backend.zip

# O usa 7-Zip / WinRAR manualmente
```

---

## 4️⃣ **SUBIR A VPS VIA PORTAINER**

### **Paso 4.1: Acceder a Portainer**

```
1. Abre: https://iagentekportainer.iagentek.com.mx
2. Login con tu usuario admin
3. Click en tu environment: "primary"
```

### **Paso 4.2: Crear el Stack**

```
1. En el menú lateral: Stacks
2. Click: "+ Add stack"
3. Configurar:
   
   Name: iagentek-backend
   
   Build method: Upload
   
   4. Click "Upload" y selecciona: iagentek-backend.zip
   
   5. O si prefieres usar el editor:
      - Copia el contenido de docker-compose.yml
      - Pégalo en el editor
```

### **Paso 4.3: Configurar Variables de Entorno**

```
En la sección "Environment variables":

1. Click "Add environment variable"
2. Agregar una por una:

   Name: SUPABASE_URL
   Value: https://iagenteksupabase.iagentek.com.mx

   Name: SUPABASE_ANON_KEY
   Value: tu_clave_aqui...

   Name: SUPABASE_SERVICE_KEY
   Value: tu_clave_aqui...

   Name: DATABASE_URL
   Value: postgresql://postgres:[PASSWORD]@db...

   Name: OPENAI_API_KEY
   Value: sk-proj-YOUR_OPENAI_API_KEY_HERE...

   Name: ALLOWED_ORIGINS
   Value: https://iagentek.com.mx,https://www.iagentek.com.mx

   Name: STORAGE_BUCKET_NAME
   Value: TalentMatcher_cvs

O mejor aún:

3. Click "Load variables from .env file"
4. Pega todo el contenido de .env.production
```

### **Paso 4.4: Deploy**

```
1. Scroll hasta abajo
2. Click: "Deploy the stack"
3. Espera 2-3 minutos (build + start)
```

---

## 5️⃣ **VERIFICAR DESPLIEGUE**

### **Paso 5.1: Verificar en Portainer**

```
1. Ve a: Stacks → iagentek-backend
2. Verifica:
   
   Status: ✅ Running (verde)
   
3. Click en el contenedor: iagentek-backend
4. Ve a: Logs
5. Deberías ver:
   
   "API iniciada en modo: production"
   (o ningún log si está en producción estricta)
```

### **Paso 5.2: Verificar Backend**

```bash
# Desde tu PC o desde el navegador:
curl https://api.iagentek.com.mx/

# Deberías ver:
{
  "message": "IAgentek Talent Matcher API",
  "version": "1.0.0",
  "status": "running"
}
```

### **Paso 5.3: Verificar /docs (Debería estar deshabilitado)**

```
https://api.iagentek.com.mx/docs

# Deberías ver:
404 Not Found
(porque está deshabilitado en producción)
```

### **Paso 5.4: Verificar Frontend**

```
1. Abre: https://iagentek.com.mx
2. La interfaz debería cargar correctamente
3. Presiona F12 → Network
4. Sube un CV de prueba
5. Verifica que las llamadas vayan a:
   https://api.iagentek.com.mx/match
```

---

## 6️⃣ **PRUEBA FUNCIONAL COMPLETA**

```
1. Abre: https://iagentek.com.mx
2. Sube un CV (PDF)
3. Pega una descripción de vacante
4. Click "Analizar Afinidad"
5. Espera 15-20 segundos
6. Verifica:
   ✅ Score se muestra
   ✅ Métodos de evaluación visibles
   ✅ Recomendaciones aparecen
   ✅ Perfil del candidato se muestra
   ✅ Resumen ejecutivo generado
```

### **Si algo falla:**

```bash
# Ver logs del backend en Portainer:
1. Stacks → iagentek-backend
2. Click en contenedor
3. Logs

# O desde SSH en tu VPS:
docker logs iagentek-backend
```

---

## 7️⃣ **MONITOREO CONTINUO**

### **En Portainer:**

```
Dashboard:
- Estado del stack
- Uso de CPU/RAM
- Logs en tiempo real

Quick Actions:
- Restart container
- Stop/Start
- Ver stats
```

### **Health Checks:**

```bash
# El backend tiene health check automático cada 30s
# Puedes verlo en Portainer → Container Details → Health
```

---

## 8️⃣ **ACTUALIZACIONES FUTURAS**

### **Para actualizar el backend:**

```
1. En Portainer: Stacks → iagentek-backend
2. Click: "Editor"
3. Modifica lo que necesites
4. Click: "Update the stack"
5. Checkbox: ✅ Re-pull image and redeploy
6. Click: "Update"
```

### **Para actualizar el frontend:**

```
1. En tu PC:
   cd frontend
   npm run build -- --configuration production

2. Subir nuevos archivos a Hostinger (FTP)
   Sobreescribe los archivos antiguos
```

---

## 🔧 **TROUBLESHOOTING**

### **❌ Error: Backend no responde**

```bash
# Verificar que el contenedor esté corriendo:
docker ps | grep iagentek

# Ver logs:
docker logs iagentek-backend --tail 100

# Reiniciar:
docker restart iagentek-backend
```

### **❌ Error: CORS bloqueado**

```
Causa: ALLOWED_ORIGINS mal configurado
Solución:
1. Portainer → Stack → iagentek-backend
2. Environment variables
3. ALLOWED_ORIGINS = https://iagentek.com.mx,https://www.iagentek.com.mx
4. Update stack
```

### **❌ Error: 502 Bad Gateway**

```
Causa: Backend no está escuchando o Traefik no lo encuentra
Solución:
1. Verificar que backend esté running
2. Verificar labels de Traefik en docker-compose.yml
3. Verificar que la red traefik_default exista
```

### **❌ Error: OpenAI API**

```
Causa: API Key inválida o sin créditos
Solución:
1. Ve a: platform.openai.com
2. Verifica tu API key
3. Verifica que tengas créditos
4. Actualiza en Portainer → Variables
```

---

## 📊 **CHECKLIST FINAL**

### **DNS:**
- [ ] iagentek.com.mx → IP del VPS
- [ ] www.iagentek.com.mx → IP del VPS
- [ ] api.iagentek.com.mx → IP del VPS

### **Frontend (Hostinger):**
- [ ] Build completado
- [ ] Archivos subidos a public_html/
- [ ] .htaccess incluido
- [ ] environment.prod.ts con URL correcta

### **Backend (VPS):**
- [ ] Stack creado en Portainer
- [ ] Variables de entorno configuradas
- [ ] Contenedor running
- [ ] Health check OK
- [ ] API responde en /

### **Integración:**
- [ ] Frontend carga correctamente
- [ ] Llamadas API funcionan
- [ ] Análisis de CV funciona
- [ ] Datos se guardan en Supabase

### **Seguridad:**
- [ ] /docs no accesible (404)
- [ ] CORS configurado
- [ ] Credenciales en variables de entorno
- [ ] No hay logs sensibles

---

## 🎉 **¡LISTO PARA PRODUCCIÓN!**

Tu aplicación está ahora disponible en:

```
🌐 Frontend:  https://iagentek.com.mx
🔧 Backend:   https://api.iagentek.com.mx
🗄️ Database:  Supabase (ya configurado)
```

### **Costos Mensuales:**

```
VPS:         $X/mes (ya lo tienes)
Hostinger:   $X/mes (ya lo tienes)
Supabase:    $0 (free tier)
OpenAI:      $2-5/mes (según uso)
─────────────────────────────
Total Extra: ~$2-5/mes
```

---

## 📞 **SOPORTE**

Si necesitas ayuda:

```
📧 Email: azull.samael@gmail.com
📱 Portainer: iagentekportainer.iagentek.com.mx
🔍 Logs: docker logs iagentek-backend
```

---

**¡Felicidades! Tu proyecto está en producción.** 🚀✨

**Desarrollado por Samael Hernández**  
Con seguridad enterprise y despliegue profesional

