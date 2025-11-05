# 🚀 DESPLEGAR BACKEND EN PORTAINER - PASO A PASO

**Backend API:** `api.talentmatcher.iagentek.com.mx`

---

## ✅ **REQUISITOS PREVIOS**

Verifica que tengas:

```
✓ VPS con Docker funcionando
✓ Portainer instalado y funcionando
✓ Traefik corriendo (ya lo tienes)
✓ Frontend funcionando en Hostinger ✅
✓ Supabase configurado con tablas ✅
✓ Credenciales de Supabase (URL, keys, password)
✓ OpenAI API Key
```

---

## 📋 **PASO 1: CONFIGURAR DNS (Hostinger)**

### **1.1 Agregar registro DNS para el backend**

```
1. Ve a: https://hpanel.hostinger.com/
2. Dominios → iagentek.com.mx → Zona DNS
3. Agregar nuevo registro:

   ┌──────────────────────────────────────────┐
   │ Tipo: A                                  │
   │ Nombre: api.talentmatcher              │
   │ Apunta a: [IP_DE_TU_VPS]                 │
   │ TTL: 3600                                │
   └──────────────────────────────────────────┘

4. Guardar
```

### **1.2 Esperar propagación**

```
⏰ Tiempo: 5-30 minutos (a veces hasta 24h)

Verificar en: https://dnschecker.org/
Busca: api.talentmatcher.iagentek.com.mx
```

---

## 📋 **PASO 2: OBTENER CREDENCIALES**

### **2.1 Credenciales de Supabase**

```
1. Abre: https://app.supabase.com/
2. Selecciona tu proyecto
3. Ve a: Settings → API

   Copia:
   📋 Project URL: https://xxxxx.supabase.co
   📋 anon/public key: eyJhbGciOiJI...
   📋 service_role key: eyJhbGciOiJI...

4. Ve a: Settings → Database

   Copia:
   📋 Host: db.xxxxx.supabase.co
   📋 Password: tu_password_postgres

5. Construye la DATABASE_URL:
   postgresql://postgres:[TU_PASSWORD]@db.xxxxx.supabase.co:5432/postgres
```

### **2.2 OpenAI API Key**

```
1. Abre: https://platform.openai.com/api-keys
2. Crea una nueva API key o copia una existente
3. Copia la key completa:
   📋 sk-proj-YOUR_OPENAI_API_KEY_HERE
4. Verifica que tengas créditos ($5+ recomendado)
```

### **2.3 Preparar archivo de variables**

```
1. Abre: ENV_PRODUCTION_TEMPLATE.txt
2. Reemplaza TODOS los valores "tu_..." con tus credenciales reales
3. Guarda una copia con tus datos reales (NO la subas a Git)
```

---

## 📋 **PASO 3: ACCEDER A PORTAINER**

### **3.1 Login**

```
1. Abre tu Portainer:
   URL: https://iagentekportainer.iagentek.com.mx
   (o la URL que uses)

2. Login con tu usuario admin

3. Selecciona tu environment:
   Click en: "primary" (o el nombre que uses)
```

---

## 📋 **PASO 4: CREAR STACK EN PORTAINER**

### **4.1 Crear nuevo stack**

```
1. En el menú lateral → Stacks
2. Click: "+ Add stack"
3. Configurar:

   ┌──────────────────────────────────────────┐
   │ Name: talent-matcher-backend             │
   │                                          │
   │ Build method:                            │
   │   🔘 Web editor                          │
   │   ⚪ Upload                              │
   │   ⚪ Repository                          │
   └──────────────────────────────────────────┘
```

### **4.2 Copiar docker-compose.yml**

```
1. En tu PC, abre el archivo:
   C:\Users\azull\OneDrive\Desktop\IAGENTEK TALENT MATCHER\docker-compose.yml

2. Copia TODO el contenido (Ctrl+A, Ctrl+C)

3. En Portainer, pega en el editor Web
```

### **4.3 Configurar variables de entorno**

```
Scroll hasta: "Environment variables"

OPCIÓN A (Recomendada - Más fácil):
──────────────────────────────────────
1. Click: "Advanced mode"
2. Copia TODO el contenido de ENV_PRODUCTION_TEMPLATE.txt
   (con tus credenciales reales ya reemplazadas)
3. Pégalo en el cuadro de texto

OPCIÓN B (Manual - Más laborioso):
──────────────────────────────────────
1. Click: "+ Add environment variable"
2. Agrega una por una:

   SUPABASE_URL = https://xxxxx.supabase.co
   SUPABASE_ANON_KEY = eyJhbGci...
   SUPABASE_SERVICE_KEY = eyJhbGci...
   DATABASE_URL = postgresql://postgres:...
   STORAGE_BUCKET_NAME = TalentMatcher_cvs
   OPENAI_API_KEY = sk-proj-YOUR_OPENAI_API_KEY_HERE...
   ALLOWED_ORIGINS = https://talentmatcher.iagentek.com.mx
   ENVIRONMENT = production
   PORT = 8000
   MAX_FILE_SIZE_MB = 10
```

---

## 📋 **PASO 5: DESPLEGAR**

### **5.1 Verificar todo antes de desplegar**

```
Checklist:
✓ docker-compose.yml pegado en el editor
✓ Variables de entorno configuradas
✓ ALLOWED_ORIGINS con tu dominio correcto
✓ Todas las credenciales reemplazadas
✓ No hay valores "tu_..." sin reemplazar
```

### **5.2 Deploy**

```
1. Scroll hasta el final
2. Click: "Deploy the stack"
3. Espera...

   El proceso toma 3-5 minutos:
   🔄 Descargando imagen base de Python
   🔄 Instalando dependencias (requirements.txt)
   🔄 Copiando código
   🔄 Construyendo imagen
   🔄 Iniciando contenedor
```

### **5.3 Ver progreso**

```
Portainer mostrará en tiempo real:

📦 Building...
   ├── Step 1/10 : FROM python:3.13-slim
   ├── Step 2/10 : WORKDIR /app
   ├── Step 3/10 : COPY requirements.txt .
   ├── Step 4/10 : RUN pip install...
   └── ...

🚀 Starting...

✅ Running
```

---

## 🔍 **PASO 6: VERIFICACIONES**

### **6.1 Verificar en Portainer**

```
1. Ve a: Stacks → talent-matcher-backend
2. Verifica:

   Status: ✅ 1 running (verde)

3. Click en el contenedor: iagentek-backend
4. Ve a: Logs
5. Verifica que no haya errores rojos
```

### **6.2 Verificar Health Check**

```
1. En Container Details
2. Ve a: Health
3. Debe decir:

   Status: ✅ Healthy
   
   (Espera 30-60 segundos después del inicio)
```

### **6.3 Verificar API responde**

```
Abre en tu navegador:
https://api.talentmatcher.iagentek.com.mx/

Deberías ver:
{
  "message": "IAgentek Talent Matcher API",
  "version": "1.0.0",
  "status": "running",
  "docs": "disabled"
}

✅ Si ves esto = Backend funcionando!
```

### **6.4 Verificar /docs deshabilitado**

```
Abre:
https://api.talentmatcher.iagentek.com.mx/docs

Deberías ver:
404 Not Found

✅ Esto es correcto (seguridad en producción)
```

### **6.5 Verificar HTTPS**

```
Verifica en el navegador:
✅ Candado verde en la barra de direcciones
✅ Certificado SSL válido (Traefik + Let's Encrypt)
```

---

## 🧪 **PASO 7: PRUEBA FUNCIONAL COMPLETA**

### **7.1 Prueba desde el frontend**

```
1. Abre: https://talentmatcher.iagentek.com.mx/
2. Presiona F12 (DevTools)
3. Ve a: Network
4. Sube un CV de prueba
5. Pega una descripción de vacante
6. Click: "Analizar Afinidad"
7. Espera 15-30 segundos
```

### **7.2 Verifica que aparezca**

```
✅ Score final (ej: 85%)
✅ Descripción del nivel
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

### **7.3 Verifica en Supabase**

```
1. Abre: https://app.supabase.com/
2. Table Editor
3. Verifica las tablas:

   talentmatcher_cvs:
   ✅ Nuevo registro con el CV analizado

   talentmatcher_vacantes:
   ✅ Nuevo registro con la vacante

   talentmatcher_matches:
   ✅ Nuevo registro con el resultado del matching
```

---

## 🔧 **TROUBLESHOOTING**

### **❌ Error: Backend no responde**

```
Causa: Contenedor no está corriendo

Solución:
1. Portainer → Stacks → talent-matcher-backend
2. Verifica Status = Running
3. Si está Stopped → Click "Start"
4. Si está en Error → Ver Logs
```

### **❌ Error: 502 Bad Gateway**

```
Causa: Traefik no encuentra el backend

Solución:
1. Verifica que Traefik esté corriendo:
   docker ps | grep traefik

2. Verifica el label en docker-compose.yml:
   Host(`api.talentmatcher.iagentek.com.mx`)

3. Verifica que la red traefik_default exista:
   docker network ls

4. Verifica DNS:
   ping api.talentmatcher.iagentek.com.mx
```

### **❌ Error: CORS bloqueado**

```
Causa: ALLOWED_ORIGINS mal configurado

Solución:
1. Portainer → Stacks → talent-matcher-backend
2. Editor
3. Verifica la variable:
   ALLOWED_ORIGINS=https://talentmatcher.iagentek.com.mx
4. NO debe terminar en "/"
5. Update the stack
```

### **❌ Error: OpenAI API**

```
Causa: API Key inválida o sin créditos

Solución:
1. Ve a: https://platform.openai.com/
2. Verifica tu API key
3. Verifica que tengas créditos ($5+)
4. Si cambias la key:
   - Portainer → Stacks → talent-matcher-backend
   - Editor → Actualiza OPENAI_API_KEY
   - Update the stack
```

### **❌ Error: Supabase connection**

```
Causa: Credenciales incorrectas

Solución:
1. Verifica en Supabase Dashboard
2. Settings → API → Verifica keys
3. Settings → Database → Verifica password
4. Actualiza en Portainer si es necesario
```

---

## 📊 **CHECKLIST FINAL**

```
DNS:
✅ api.talentmatcher.iagentek.com.mx → IP VPS

PORTAINER:
✅ Stack creado
✅ Variables de entorno configuradas
✅ Contenedor running (verde)
✅ Health check = Healthy
✅ Logs sin errores críticos

API:
✅ Responde en /
✅ /docs no accesible (404)
✅ HTTPS funcionando
✅ Sin errores de certificado

INTEGRACIÓN:
✅ Frontend conecta con backend
✅ No hay errores de CORS
✅ Análisis de CV funciona
✅ Datos se guardan en Supabase
✅ Todas las secciones del perfil aparecen
```

---

## 🎉 **¡PRODUCCIÓN COMPLETA!**

Si completaste todos los pasos:

```
╔═══════════════════════════════════════════════════╗
║                                                   ║
║  ✅ SISTEMA COMPLETO EN PRODUCCIÓN               ║
║                                                   ║
║  🌐 Frontend:                                     ║
║     https://talentmatcher.iagentek.com.mx        ║
║                                                   ║
║  🔧 Backend:                                      ║
║     https://api.talentmatcher.iagentek.com.mx    ║
║                                                   ║
║  🗄️ Database:                                     ║
║     Supabase (PostgreSQL + pgvector)             ║
║                                                   ║
║  🤖 IA:                                           ║
║     OpenAI GPT-4o + GPT-3.5                      ║
║                                                   ║
║  ⚡ Features:                                     ║
║     • Análisis inteligente de CV                 ║
║     • Matching avanzado                          ║
║     • Extracción de URLs                         ║
║     • Resumen ejecutivo con IA                   ║
║     • Perfil completo del candidato              ║
║     • Persistencia en Supabase                   ║
║     • HTTPS seguro                               ║
║     • Responsive design                          ║
║                                                   ║
╚═══════════════════════════════════════════════════╝
```

---

## 💰 **COSTOS MENSUALES**

```
┌───────────────────────────────────────┐
│ VPS (ya lo tienes)        ~$X/mes    │
│ Hostinger (ya lo tienes)  ~$X/mes    │
│ Supabase Free Tier        $0/mes ✅  │
│ OpenAI API (según uso)    $2-10/mes  │
│                                       │
│ ─────────────────────────────────────  │
│ EXTRA MENSUAL:            $2-10/mes  │
│                                       │
│ 💡 ~200 análisis/mes = $5            │
└───────────────────────────────────────┘
```

---

## 📞 **MONITOREO CONTINUO**

### **En Portainer:**

```
Dashboard:
  → Estado del stack
  → Uso de CPU/RAM
  → Logs en tiempo real
  → Health checks

Quick Actions:
  → Restart container
  → Stop/Start
  → Ver estadísticas
  → Actualizar variables
```

### **Comandos útiles (SSH):**

```bash
# Ver contenedor corriendo
docker ps | grep iagentek

# Ver logs
docker logs iagentek-backend --tail 100 -f

# Reiniciar
docker restart iagentek-backend

# Ver recursos
docker stats iagentek-backend
```

---

## 🔄 **ACTUALIZACIONES FUTURAS**

### **Para actualizar código:**

```
1. En Portainer:
   Stacks → talent-matcher-backend

2. Editor

3. Haz tus cambios

4. Click: "Update the stack"

5. ✅ Re-pull image and redeploy

6. Click: "Update"

7. Espera 2-3 minutos
```

---

## 🎯 **¡FELICIDADES!**

Tu proyecto **IAgentek Talent Matcher** está ahora **100% en producción** y listo para ayudar a empresas a encontrar al candidato perfecto usando **Inteligencia Artificial**.

```
🌟 Características destacadas:
   • Matching inteligente con IA
   • Análisis semántico avanzado
   • Scores balanceados y realistas
   • Perfil completo del candidato
   • Resumen ejecutivo generado por IA
   • Persistencia en base de datos
   • Diseño premium responsivo
   • Seguridad enterprise
```

---

**Desarrollado por Samael Hernández**  
Con arquitectura cloud-native y tecnología 2025 ✨


