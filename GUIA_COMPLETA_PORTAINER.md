# 🚀 GUÍA COMPLETA: DESPLEGAR BACKEND EN PORTAINER

**Proyecto:** IAgentek Talent Matcher  
**Backend URL:** `api.talentmatcher.iagentek.com.mx`  
**Tiempo estimado:** 10-15 minutos

---

## ✅ **REQUISITOS PREVIOS (Ya los tienes)**

```
✓ Portainer funcionando: https://iagentekportainer.iagentek.com.mx
✓ Usuario: admin
✓ Password: iagentek_123
✓ Traefik corriendo (ya está en tu VPS)
✓ Supabase funcionando (ya está en tu VPS)
✓ Frontend funcionando (ya está en Hostinger)
✓ Credenciales listas (ver abajo)
```

---

## 📋 **PASO 1: ABRIR PORTAINER**

### **1.1 Login:**
```
1. Abre: https://iagentekportainer.iagentek.com.mx
2. Usuario: admin
3. Password: iagentek_123
4. Click: "Login"
```

### **1.2 Seleccionar Environment:**
```
1. Click en tu environment: "primary"
   (o el nombre que tengas configurado)
```

---

## 📋 **PASO 2: CREAR NUEVO STACK**

### **2.1 Ir a Stacks:**
```
1. En el menú lateral izquierdo
2. Click en: "Stacks"
3. Verás tu lista de stacks actuales:
   - minio
   - monitor
   - n8n
   - nocodb
   - odoo
   - portainer
   - postgres
   - supabase
   - traefik
```

### **2.2 Agregar nuevo stack:**
```
1. Click en el botón: "+ Add stack" (arriba a la derecha)
2. Se abre la página "Create stack"
```

---

## 📋 **PASO 3: CONFIGURAR EL STACK**

### **3.1 Nombre del Stack:**
```
En el campo "Name", escribe:

talent-matcher

📝 Nota: Usa este nombre exacto (minúsculas, con guión)
```

### **3.2 Build Method:**
```
Selecciona:
🔘 Web editor

(Deja sin marcar "Upload" y "Repository")
```

---

## 📋 **PASO 4: PEGAR DOCKER-COMPOSE.YML**

### **4.1 Copiar el contenido:**

En el editor Web de Portainer, pega EXACTAMENTE este contenido:

```yaml
version: '3.8'

services:
  backend:
    build:
      context: ./backend
      dockerfile: Dockerfile
    container_name: iagentek-backend
    restart: unless-stopped
    environment:
      SUPABASE_URL: ${SUPABASE_URL}
      SUPABASE_ANON_KEY: ${SUPABASE_ANON_KEY}
      SUPABASE_SERVICE_KEY: ${SUPABASE_SERVICE_KEY}
      DATABASE_URL: ${DATABASE_URL}
      STORAGE_BUCKET_NAME: ${STORAGE_BUCKET_NAME:-TalentMatcher_cvs}
      OPENAI_API_KEY: ${OPENAI_API_KEY}
      ENVIRONMENT: production
      PORT: 8000
      ALLOWED_ORIGINS: ${ALLOWED_ORIGINS}
      MAX_FILE_SIZE_MB: 10
    
    networks:
      - traefik_default
    
    labels:
      - "traefik.enable=true"
      - "traefik.http.routers.iagentek-backend.rule=Host(`api.talentmatcher.iagentek.com.mx`)"
      - "traefik.http.routers.iagentek-backend.entrypoints=websecure"
      - "traefik.http.routers.iagentek-backend.tls.certresolver=letsencrypt"
      - "traefik.http.services.iagentek-backend.loadbalancer.server.port=8100"
      - "traefik.http.middlewares.iagentek-cors.headers.accesscontrolallowmethods=GET,POST,OPTIONS"
      - "traefik.http.middlewares.iagentek-cors.headers.accesscontrolalloworiginlist=${ALLOWED_ORIGINS}"
      - "traefik.http.middlewares.iagentek-cors.headers.accesscontrolmaxage=100"
      - "traefik.http.middlewares.iagentek-cors.headers.addvaryheader=true"
      - "traefik.http.routers.iagentek-backend.middlewares=iagentek-cors@docker"
      - "io.portainer.stack.name=iagentek"
      - "io.portainer.stack.description=IAgentek Talent Matcher - Backend API"

    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 40s
    
    deploy:
      resources:
        limits:
          cpus: '2'
          memory: 2G
        reservations:
          cpus: '0.5'
          memory: 512M

networks:
  traefik_default:
    external: true
```

### **4.2 Verificar:**
```
✓ Todo el contenido pegado
✓ Sin errores de sintaxis (Portainer los marcará en rojo)
✓ El dominio es correcto: api.talentmatcher.iagentek.com.mx
```

---

## 📋 **PASO 5: CONFIGURAR VARIABLES DE ENTORNO**

### **5.1 Scroll hacia abajo:**
```
Busca la sección: "Environment variables"
```

### **5.2 Activar modo avanzado:**
```
1. Click en: "Advanced mode"
   (Cambia de formulario a cuadro de texto)
```

### **5.3 Pegar variables de entorno:**

Copia y pega EXACTAMENTE este contenido:

```
SUPABASE_URL=https://iagenteksupabase.iagentek.com.mx
SUPABASE_ANON_KEY=YOUR_SUPABASE_KEY_HERE
SUPABASE_SERVICE_KEY=YOUR_SUPABASE_KEY_HERE
DATABASE_URL=postgresql://postgres:YOUR_DB_PASSWORD@iagenteksupabase.iagentek.com.mx:5432/postgres
STORAGE_BUCKET_NAME=TalentMatcher_cvs
OPENAI_API_KEY=sk-proj-YOUR_OPENAI_API_KEY_HERE
ALLOWED_ORIGINS=https://talentmatcher.iagentek.com.mx
ENVIRONMENT=production
PORT=8100
MAX_FILE_SIZE_MB=10
```

### **5.4 Verificar:**
```
✓ Todas las variables pegadas
✓ Sin espacios extra al inicio de cada línea
✓ Cada línea tiene el formato: VARIABLE=valor
✓ No hay líneas en blanco entre variables
```

---

## 📋 **PASO 6: DESPLEGAR EL STACK**

### **6.1 Verificación final:**
```
Antes de desplegar, verifica:

✓ Nombre del stack: talent-matcher
✓ docker-compose.yml pegado en el editor
✓ Variables de entorno configuradas
✓ Todo sin errores de sintaxis
```

### **6.2 Deploy:**
```
1. Scroll hasta el final de la página
2. Asegúrate de NO marcar ningún checkbox adicional
3. Click en el botón azul grande: "Deploy the stack"
```

### **6.3 Proceso de deploy:**
```
Portainer mostrará el progreso en tiempo real:

🔄 Building image... (2-3 minutos)
   ├── Pulling base image (python:3.13-slim)
   ├── Installing system dependencies
   ├── Installing Python packages
   ├── Copying application code
   └── Creating user and permissions

🔄 Starting container... (30 segundos)
   ├── Creating network connections
   ├── Applying Traefik labels
   └── Starting health checks

✅ Running (verde)
```

**⏰ Tiempo total: 3-5 minutos**

---

## 📋 **PASO 7: VERIFICAR EL DEPLOYMENT**

### **7.1 Verificar estado en Portainer:**
```
1. Ve a: Stacks (menú lateral)
2. Busca: talent-matcher
3. Verifica:
   
   Status: ✅ 1 running (verde)
   
   Si ves esto, ¡está funcionando!
```

### **7.2 Ver logs del contenedor:**
```
1. Click en: talent-matcher (el nombre del stack)
2. Click en: iagentek-backend (el contenedor)
3. Click en: Logs
4. Verifica que NO haya errores rojos
5. Deberías ver logs de inicio de la aplicación
```

### **7.3 Verificar health check:**
```
1. En la página del contenedor
2. Ve a la sección: "Health"
3. Debe decir:

   Status: ✅ healthy
   
   (Espera 30-60 segundos después del inicio)
```

### **7.4 Probar la API en el navegador:**
```
1. Abre una nueva pestaña
2. Ve a: https://api.talentmatcher.iagentek.com.mx/

Deberías ver:
{
  "message": "IAgentek Talent Matcher API",
  "version": "1.0.0",
  "status": "running",
  "docs": "disabled"
}

✅ Si ves esto = ¡Backend funcionando correctamente!
```

### **7.5 Verificar HTTPS:**
```
En el navegador:
✓ Candado verde en la barra de direcciones
✓ Certificado SSL válido
✓ Sin advertencias de seguridad
```

### **7.6 Verificar /docs deshabilitado:**
```
Abre: https://api.talentmatcher.iagentek.com.mx/docs

Deberías ver:
404 Not Found

✅ Esto es CORRECTO (seguridad en producción)
```

---

## 🧪 **PASO 8: PRUEBA FUNCIONAL COMPLETA**

### **8.1 Abrir el frontend:**
```
1. Abre: https://talentmatcher.iagentek.com.mx/
2. Presiona F12 (DevTools)
3. Ve a la pestaña: Network
4. Deja DevTools abierto
```

### **8.2 Hacer una prueba real:**
```
1. En el frontend, sube un CV (PDF) de prueba
2. Pega una descripción de vacante
3. Click: "Analizar Afinidad"
4. Espera 15-30 segundos
```

### **8.3 Verificar resultados:**
```
Deberías ver:

✅ Score final (ej: 85%)
✅ Descripción del nivel de match
✅ 3 métodos de análisis:
   - Coincidencia Semántica
   - Coincidencia de Habilidades
   - Años de Experiencia
✅ Recomendaciones
✅ Perfil completo del candidato:
   - Información de contacto
   - Enlaces (LinkedIn, GitHub, etc)
   - Resumen ejecutivo
   - Habilidades categorizadas
   - Experiencia laboral
   - Educación
   - Idiomas y certificaciones
```

### **8.4 Verificar en DevTools:**
```
En la pestaña Network:
✓ Petición a /match con status 200
✓ No hay errores de CORS
✓ Respuesta JSON completa
```

### **8.5 Verificar en Supabase:**
```
1. Abre: https://iagenteksupabase.iagentek.com.mx
   (o accede desde tu VPS)

2. Verifica las tablas:
   
   talentmatcher_cvs:
   ✅ Nuevo registro con el CV

   talentmatcher_vacantes:
   ✅ Nuevo registro con la vacante

   talentmatcher_matches:
   ✅ Nuevo registro con el resultado
```

---

## 🔧 **TROUBLESHOOTING**

### **❌ Error: "Network traefik_default not found"**

**Causa:** La red de Traefik no existe

**Solución:**
```bash
# Conecta a tu VPS por SSH
ssh root@tu-vps-ip

# Verifica redes existentes
docker network ls

# Si no ves traefik_default, créala:
docker network create traefik_default

# Redespliega el stack en Portainer
```

---

### **❌ Error: "502 Bad Gateway"**

**Causa:** Traefik no encuentra el backend

**Solución:**
```
1. Verifica que Traefik esté corriendo:
   Portainer → Stacks → traefik → Status: Running

2. Verifica el label en docker-compose.yml:
   Host(`api.talentmatcher.iagentek.com.mx`)

3. Verifica que el contenedor esté en la red correcta:
   Portainer → Containers → iagentek-backend → Networks

4. Reinicia el stack:
   Portainer → Stacks → talent-matcher → Stop → Start
```

---

### **❌ Error: Build failed**

**Causa:** Error al construir la imagen Docker

**Solución:**
```
1. Ve a los logs del build:
   Portainer → Stacks → talent-matcher → Logs

2. Busca líneas con ERROR en rojo

3. Problemas comunes:
   - Falta archivo Dockerfile → Verifica que exista backend/Dockerfile
   - Error en requirements.txt → Verifica sintaxis
   - Sin acceso a internet → Verifica conectividad del VPS
```

---

### **❌ Error: "CORS blocked"**

**Causa:** Frontend no puede llamar al backend

**Solución:**
```
1. Verifica ALLOWED_ORIGINS en las variables:
   Debe ser: https://talentmatcher.iagentek.com.mx
   (Sin "/" al final)

2. Actualiza las variables:
   Portainer → Stacks → talent-matcher → Editor
   Verifica la variable ALLOWED_ORIGINS
   Click: "Update the stack"

3. Espera 1 minuto y prueba de nuevo
```

---

### **❌ Error: OpenAI API**

**Causa:** API Key inválida o sin créditos

**Solución:**
```
1. Ve a: https://platform.openai.com/
2. Verifica tu API key
3. Verifica que tengas créditos ($5+ recomendado)
4. Si cambias la key:
   Portainer → Stacks → talent-matcher → Editor
   Actualiza OPENAI_API_KEY
   Click: "Update the stack"
```

---

### **❌ Error: Supabase connection failed**

**Causa:** No puede conectar a Supabase

**Solución:**
```
1. Verifica que Supabase esté corriendo:
   Portainer → Stacks → supabase → Status: Running

2. Verifica DATABASE_URL:
   postgresql://postgres:YOUR_DB_PASSWORD@iagenteksupabase.iagentek.com.mx:5432/postgres
   
3. Prueba conectar manualmente desde el backend:
   Portainer → Containers → iagentek-backend → Console
   
   psql postgresql://postgres:YOUR_DB_PASSWORD@iagenteksupabase.iagentek.com.mx:5432/postgres
```

---

### **❌ Error: Health check failing**

**Causa:** El health check no pasa

**Solución:**
```
1. Ve a los logs:
   Portainer → Containers → iagentek-backend → Logs

2. Busca errores al iniciar la aplicación

3. Verifica que el puerto 8100 esté libre:
   docker ps | grep 8000

4. Si hay otro servicio en 8000, cámbialo en docker-compose.yml
```

---

## 📊 **CHECKLIST FINAL**

```
PORTAINER:
✅ Stack creado: talent-matcher
✅ Container name: iagentek-backend
✅ Status: Running (verde)
✅ Health check: Healthy
✅ Logs sin errores críticos

NETWORKING:
✅ Red: traefik_default
✅ Labels de Traefik correctos
✅ Puerto 8000 expuesto

API:
✅ Responde en: https://api.talentmatcher.iagentek.com.mx/
✅ /docs no accesible (404)
✅ HTTPS funcionando
✅ Certificado SSL válido

INTEGRACIÓN:
✅ Frontend conecta con backend
✅ No hay errores de CORS
✅ Análisis de CV funciona
✅ Datos se guardan en Supabase
✅ Todas las features funcionan
```

---

## 🎉 **¡PRODUCCIÓN COMPLETA!**

Si completaste todos los pasos y el checklist:

```
╔═══════════════════════════════════════════════════╗
║                                                   ║
║  ✅ SISTEMA 100% EN PRODUCCIÓN                   ║
║                                                   ║
║  🌐 Frontend:                                     ║
║     https://talentmatcher.iagentek.com.mx        ║
║                                                   ║
║  🔧 Backend:                                      ║
║     https://api.talentmatcher.iagentek.com.mx    ║
║                                                   ║
║  🗄️ Database:                                     ║
║     Supabase en VPS                              ║
║                                                   ║
║  🤖 IA:                                           ║
║     OpenAI GPT-4o + GPT-3.5                      ║
║                                                   ║
╚═══════════════════════════════════════════════════╝
```

---

## 💰 **COSTOS MENSUALES**

```
┌────────────────────────────────────┐
│ VPS (ya lo tienes)      ~$X/mes   │
│ Hostinger (ya tienes)   ~$X/mes   │
│ Supabase (self-hosted)  $0/mes ✅ │
│ OpenAI API (uso)        $2-10/mes │
│                                    │
│ ─────────────────────────────────  │
│ EXTRA MENSUAL:          $2-10/mes │
└────────────────────────────────────┘
```

---

## 📞 **MONITOREO**

### **Dashboard en Portainer:**
```
1. Ve a: Stacks → talent-matcher
2. Monitorea:
   - Status (Running/Stopped)
   - Logs en tiempo real
   - CPU/RAM usage
   - Health checks
```

### **Reiniciar si es necesario:**
```
1. Portainer → Stacks → talent-matcher
2. Click: "Stop"
3. Espera 10 segundos
4. Click: "Start"
```

### **Ver logs en tiempo real:**
```
1. Portainer → Containers → iagentek-backend
2. Click: "Logs"
3. Activa: "Auto-refresh"
```

---

## 🔄 **ACTUALIZACIONES FUTURAS**

### **Para actualizar código:**
```
1. Portainer → Stacks → talent-matcher
2. Click: "Editor"
3. Haz cambios en docker-compose.yml o variables
4. Click: "Update the stack"
5. ✅ Re-pull image and redeploy
6. Click: "Update"
7. Espera 3-5 minutos
```

---

## 🎯 **NOMBRES Y CONFIGURACIÓN**

### **Nombres usados:**
```
Stack name:        talent-matcher
Container name:    iagentek-backend
Network:           traefik_default
Domain:            api.talentmatcher.iagentek.com.mx
Frontend domain:   talentmatcher.iagentek.com.mx
Supabase domain:   iagenteksupabase.iagentek.com.mx
```

### **Puertos:**
```
Backend:  8000 (interno)
HTTPS:    443 (Traefik maneja esto)
```

### **Recursos asignados:**
```
CPU max:     2 cores
Memory max:  2 GB
CPU min:     0.5 cores
Memory min:  512 MB
```

---

## 📖 **ARCHIVOS DE REFERENCIA**

En tu proyecto, tienes estos archivos útiles:

```
docker-compose.yml              ← Configuración del stack
ENV_PRODUCCION_LISTO.txt       ← Variables de entorno
DESPLEGAR_BACKEND_PORTAINER.md ← Guía alternativa
GUIA_COMPLETA_PORTAINER.md     ← Este documento
```

---

## ✅ **RESUMEN RÁPIDO**

```
1. Abrir Portainer → Login
2. Stacks → + Add stack
3. Name: talent-matcher
4. Pegar docker-compose.yml
5. Pegar variables de entorno
6. Deploy the stack
7. Esperar 3-5 minutos
8. Verificar que funcione
9. Probar desde el frontend
10. ¡Listo! 🎉
```

---

**Desarrollado por Samael Hernández**  
Con arquitectura cloud-native profesional ✨

---

## 📞 **SOPORTE**

Si tienes problemas:

1. Revisa la sección TROUBLESHOOTING
2. Ve los logs en Portainer
3. Verifica las variables de entorno
4. Reinicia el stack si es necesario

**¡Tu sistema está listo para producción!** 🚀

