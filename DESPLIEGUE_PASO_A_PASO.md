# 🚀 DESPLIEGUE A PRODUCCIÓN - GUÍA PASO A PASO

**¡Tu proyecto IAgentek Talent Matcher está listo para el mundo!** 🌍

---

## 📊 **ARQUITECTURA FINAL**

```
┌──────────────────────────────────────────────────────┐
│                                                      │
│  🌍 Usuario                                          │
│    ↓                                                 │
│  🌐 iagentek.com.mx (TU DOMINIO)                     │
│    ↓                                                 │
│  ┌─────────────────────────────────────────────┐    │
│  │  📦 HOSTINGER                               │    │
│  │  Frontend (Angular 19)                      │    │
│  │  - HTML, CSS, JavaScript                    │    │
│  │  - Estático, súper rápido                   │    │
│  └─────────────────────────────────────────────┘    │
│    ↓ API Calls                                      │
│  ┌─────────────────────────────────────────────┐    │
│  │  💻 TU VPS + PORTAINER                      │    │
│  │  Backend (Python + FastAPI)                 │    │
│  │  - api.iagentek.com.mx                      │    │
│  │  - Docker + Traefik                         │    │
│  │  - IA Processing                            │    │
│  └─────────────────────────────────────────────┘    │
│    ↓ Database + Storage                             │
│  ┌─────────────────────────────────────────────┐    │
│  │  🗄️ SUPABASE                                │    │
│  │  PostgreSQL + pgvector                      │    │
│  │  - Tablas, funciones, storage               │    │
│  └─────────────────────────────────────────────┘    │
│                                                      │
└──────────────────────────────────────────────────────┘
```

---

## ✅ **PREREQUISITOS (Verifica que tengas todo)**

```
┌──────────────────────────────────────────┐
│ ☑️ Cuenta Hostinger (para frontend)     │
│ ☑️ VPS con Docker (ya lo tienes)        │
│ ☑️ Portainer funcionando                │
│ ☑️ Traefik funcionando                  │
│ ☑️ Dominio: iagentek.com.mx             │
│ ☑️ Cuenta Supabase configurada          │
│ ☑️ OpenAI API Key válida                │
│ ☑️ FileZilla (para subir archivos)      │
└──────────────────────────────────────────┘
```

**¿Tienes todo?** ✅ ¡Perfecto! ¡Empecemos! 🚀

---

# 🎯 **PARTE 1: PREPARAR SUPABASE**

## **PASO 1: Verificar que Supabase esté configurado**

### 1.1 Entra a tu dashboard de Supabase:
```
https://app.supabase.com/
```

### 1.2 Verifica que tengas estas tablas:
```sql
✅ talentmatcher_cvs
✅ talentmatcher_vacantes
✅ talentmatcher_matches
```

### 1.3 Verifica el Storage Bucket:
```
✅ TalentMatcher_cvs (bucket para PDFs)
```

### 1.4 Copia tus credenciales:
```
1. Ve a: Settings → API
2. Copia y guarda:
   
   📋 Project URL: https://xxxxxxxxxx.supabase.co
   📋 anon/public key: YOUR_SUPABASE_KEY_HERE
   📋 service_role key: YOUR_SUPABASE_KEY_HERE

3. Ve a: Settings → Database
4. Copia:
   
   📋 Database Password: tu_password_postgres
```

**Guárdalas en un archivo temporal, las necesitarás después.**

---

# 🎯 **PARTE 2: PREPARAR FRONTEND**

## **PASO 2: Actualizar URL del Backend**

### 2.1 Abre este archivo:
```
frontend/src/environments/environment.prod.ts
```

### 2.2 Actualízalo con tu dominio de backend:
```typescript
export const environment = {
  production: true,
  apiUrl: 'https://api.iagentek.com.mx'  // ← Tu subdominio
};
```

**💡 Nota:** Reemplaza `api.iagentek.com.mx` con TU dominio real.

---

## **PASO 3: Compilar el Frontend**

### 3.1 Abre PowerShell en la raíz del proyecto:
```powershell
cd frontend
npm run build -- --configuration production
```

### 3.2 Espera 1-2 minutos. Verás:
```
✔ Browser application bundle generation complete.
✔ Copying assets complete.
✔ Index html generation complete.

Build at: 2025-01-30T...
```

### 3.3 Verifica que se creó:
```
frontend/dist/frontend/browser/
  ├── index.html
  ├── main-XXXXXXXX.js
  ├── polyfills-XXXXXXXX.js
  ├── styles-XXXXXXXX.css
  └── ...
```

**✅ Frontend compilado!**

---

## **PASO 4: Subir Frontend a Hostinger**

### 4.1 Conectar con FileZilla:

```
🔗 Host: ftp.iagentek.com.mx
👤 Usuario: tu_usuario_ftp (desde Hostinger panel)
🔑 Contraseña: tu_password_ftp
🚪 Puerto: 21
```

### 4.2 Navegar a public_html:
```
1. En el lado derecho (servidor), ve a:
   /public_html/

2. BORRA TODO lo que haya ahí (backup primero si tienes algo)
```

### 4.3 Subir archivos:
```
1. En el lado izquierdo (tu PC), ve a:
   C:\Users\azull\OneDrive\Desktop\IAGENTEK TALENT MATCHER\frontend\dist\frontend\browser\

2. Selecciona TODO el contenido de browser/ (NO la carpeta browser, solo su contenido)

3. Arrastra y suelta a /public_html/

4. Espera a que suban todos los archivos (1-2 minutos)
```

### 4.4 Subir .htaccess:
```
1. En el lado izquierdo, ve a:
   C:\Users\azull\OneDrive\Desktop\IAGENTEK TALENT MATCHER\frontend\

2. Busca el archivo: .htaccess

3. Súbelo también a /public_html/

   ⚠️ MUY IMPORTANTE: Este archivo permite que Angular funcione correctamente
```

### 4.5 Estructura final en public_html:
```
public_html/
├── .htaccess          ← CRÍTICO
├── index.html
├── main-ABC123.js
├── polyfills-XYZ789.js
├── styles-QWE456.css
├── favicon.ico
└── (otros archivos)
```

**✅ Frontend subido!**

---

# 🎯 **PARTE 3: CONFIGURAR DNS**

## **PASO 5: Configurar DNS en Hostinger**

### 5.1 Login en Hostinger:
```
https://hpanel.hostinger.com/
```

### 5.2 Configurar dominio principal:
```
1. Ve a: Dominios → iagentek.com.mx → Zona DNS

2. Agrega/verifica estos registros:

   ╔════════════════════════════════════════╗
   ║ Tipo: A                                ║
   ║ Nombre: @                              ║
   ║ Apunta a: [IP_DE_TU_VPS]               ║
   ║ TTL: 3600                              ║
   ╚════════════════════════════════════════╝

   ╔════════════════════════════════════════╗
   ║ Tipo: A                                ║
   ║ Nombre: www                            ║
   ║ Apunta a: [IP_DE_TU_VPS]               ║
   ║ TTL: 3600                              ║
   ╚════════════════════════════════════════╝
```

### 5.3 Configurar subdominio para backend:
```
   ╔════════════════════════════════════════╗
   ║ Tipo: A                                ║
   ║ Nombre: api                            ║
   ║ Apunta a: [IP_DE_TU_VPS]               ║
   ║ TTL: 3600                              ║
   ╚════════════════════════════════════════╝
```

### 5.4 Esperar propagación:
```
⏰ Tiempo de espera: 5-30 minutos
   (a veces hasta 24 horas, pero usualmente es rápido)

Puedes verificar en: https://dnschecker.org/
```

**✅ DNS configurado!**

---

# 🎯 **PARTE 4: PREPARAR BACKEND**

## **PASO 6: Crear archivo de variables de entorno**

### 6.1 Crea un nuevo archivo en la raíz del proyecto:
```
Nombre: .env.production
```

### 6.2 Copia este contenido y REEMPLAZA los valores:
```env
# ===================================================================
# VARIABLES DE ENTORNO - PRODUCCIÓN
# ===================================================================

# ===== Supabase =====
SUPABASE_URL=https://xxxxxxxxxx.supabase.co
SUPABASE_ANON_KEY=YOUR_SUPABASE_KEY_HERE
SUPABASE_SERVICE_KEY=YOUR_SUPABASE_KEY_HERE
DATABASE_URL=postgresql://postgres:[TU_PASSWORD]@db.xxxxxxxxxx.supabase.co:5432/postgres
STORAGE_BUCKET_NAME=TalentMatcher_cvs

# ===== OpenAI =====
OPENAI_API_KEY=sk-proj-YOUR_OPENAI_API_KEY_HERE

# ===== Configuración =====
ALLOWED_ORIGINS=https://iagentek.com.mx,https://www.iagentek.com.mx
ENVIRONMENT=production
PORT=8100
MAX_FILE_SIZE_MB=10
```

### 6.3 ⚠️ IMPORTANTE: Reemplaza estos valores:
```
📋 SUPABASE_URL: Tu Project URL de Supabase
📋 SUPABASE_ANON_KEY: Tu anon key de Supabase
📋 SUPABASE_SERVICE_KEY: Tu service_role key de Supabase
📋 DATABASE_URL: Tu connection string (con password) de Supabase
📋 OPENAI_API_KEY: Tu API key de OpenAI (sk-proj-YOUR_OPENAI_API_KEY_HERE...)
📋 ALLOWED_ORIGINS: Tu dominio real
```

**✅ Variables de entorno listas!**

---

## **PASO 7: Preparar archivos para VPS**

### 7.1 Verificar docker-compose.yml:

Abre el archivo `docker-compose.yml` en la raíz del proyecto y verifica que tenga esto:

```yaml
version: '3.8'

services:
  backend:
    build:
      context: ./backend
      dockerfile: Dockerfile
    container_name: iagentek_talent_matcher_backend
    ports:
      - "8000:8000"
    environment:
      - SUPABASE_URL=${SUPABASE_URL}
      - SUPABASE_ANON_KEY=${SUPABASE_ANON_KEY}
      - SUPABASE_SERVICE_KEY=${SUPABASE_SERVICE_KEY}
      - OPENAI_API_KEY=${OPENAI_API_KEY}
      - DATABASE_URL=${DATABASE_URL}
      - ALLOWED_ORIGINS=${ALLOWED_ORIGINS}
      - ENVIRONMENT=production
      - PORT=8100
    labels:
      - "traefik.enable=true"
      - "traefik.http.routers.iagentek-backend.rule=Host(`api.iagentek.com.mx`)"
      - "traefik.http.routers.iagentek-backend.entrypoints=websecure"
      - "traefik.http.routers.iagentek-backend.tls.certresolver=myresolver"
      - "traefik.http.services.iagentek-backend.loadbalancer.server.port=8100"
      - "traefik.docker.network=web"
    networks:
      - web

networks:
  web:
    external: true
```

**💡 IMPORTANTE:** Cambia `api.iagentek.com.mx` por TU dominio real en el label de Traefik.

---

# 🎯 **PARTE 5: DESPLEGAR EN PORTAINER**

## **PASO 8: Acceder a Portainer**

### 8.1 Abre tu Portainer:
```
https://iagentekportainer.iagentek.com.mx
(o la URL que uses para tu Portainer)
```

### 8.2 Login con tu usuario admin

### 8.3 Selecciona tu environment:
```
Click en: "primary" (o el nombre que uses)
```

---

## **PASO 9: Crear Stack en Portainer**

### 9.1 En el menú lateral:
```
Click en: Stacks
```

### 9.2 Crear nuevo stack:
```
Click en: "+ Add stack"
```

### 9.3 Configurar el stack:
```
╔═══════════════════════════════════════════════╗
║ Name: iagentek-talent-matcher                 ║
║                                               ║
║ Build method:                                 ║
║   ⚪ Web editor                               ║
║   ⚪ Upload                                   ║
║   🔵 Repository (si tienes Git)              ║
║                                               ║
║ Selecciona: Web editor                        ║
╚═══════════════════════════════════════════════╝
```

### 9.4 Copiar docker-compose.yml:
```
1. Abre el archivo docker-compose.yml de tu proyecto
2. Copia TODO el contenido
3. Pégalo en el editor de Portainer
```

### 9.5 Configurar variables de entorno:
```
Scroll hasta la sección: "Environment variables"

Opción A (Recomendada - Más fácil):
──────────────────────────────────
1. Click: "Advanced mode"
2. Pega TODO el contenido de tu archivo .env.production

Opción B (Manual):
──────────────────
1. Click: "Add environment variable"
2. Agrega una por una:
   
   SUPABASE_URL = https://...
   SUPABASE_ANON_KEY = eyJ...
   SUPABASE_SERVICE_KEY = eyJ...
   DATABASE_URL = postgresql://...
   OPENAI_API_KEY = sk-proj-YOUR_OPENAI_API_KEY_HERE...
   ALLOWED_ORIGINS = https://iagentek.com.mx,https://www.iagentek.com.mx
   ENVIRONMENT = production
   PORT = 8000
   STORAGE_BUCKET_NAME = TalentMatcher_cvs
   MAX_FILE_SIZE_MB = 10
```

---

## **PASO 10: Deploy!**

### 10.1 Verificar todo:
```
✅ Stack name: iagentek-talent-matcher
✅ docker-compose.yml pegado
✅ Variables de entorno configuradas
✅ ALLOWED_ORIGINS con tu dominio real
✅ Labels de Traefik con tu subdominio real
```

### 10.2 Desplegar:
```
1. Scroll hasta el final de la página
2. Click: "Deploy the stack"
3. Espera...

   ⏰ El proceso toma 2-5 minutos:
   - Descarga imagen base de Python
   - Instala dependencias (requirements.txt)
   - Construye la imagen Docker
   - Inicia el contenedor
```

### 10.3 Ver progreso:
```
Portainer mostrará:
   
   🔄 Building...
   🔄 Starting...
   ✅ Running
```

**✅ Backend desplegado!**

---

# 🎯 **PARTE 6: VERIFICACIONES**

## **PASO 11: Verificar en Portainer**

### 11.1 Ver el stack:
```
1. Ve a: Stacks → iagentek-talent-matcher
2. Verifica el estado:
   
   Status: ✅ 1 running (verde)
```

### 11.2 Ver logs:
```
1. Click en el contenedor: iagentek_talent_matcher_backend
2. Click en: "Logs"
3. Deberías ver logs del inicio (o ninguno si está en modo producción estricto)
```

### 11.3 Ver health:
```
1. En Container Details
2. Ve a la sección "Health"
3. Debería decir: ✅ Healthy
```

---

## **PASO 12: Verificar Backend (API)**

### 12.1 Prueba 1 - Endpoint raíz:

Abre en tu navegador:
```
https://api.iagentek.com.mx/
```

Deberías ver:
```json
{
  "message": "IAgentek Talent Matcher API",
  "version": "1.0.0",
  "status": "running",
  "docs": "disabled"
}
```

### 12.2 Prueba 2 - /docs debe estar deshabilitado:
```
https://api.iagentek.com.mx/docs

Deberías ver: 404 Not Found
(esto es correcto, está deshabilitado en producción)
```

### 12.3 Prueba 3 - HTTPS debe funcionar:
```
✅ El candado verde debe aparecer en el navegador
✅ Certificado SSL válido (gracias a Traefik)
```

**✅ Backend funcionando!**

---

## **PASO 13: Verificar Frontend**

### 13.1 Abre tu sitio:
```
https://iagentek.com.mx
```

### 13.2 Verifica que cargue:
```
✅ Logo IAgentek visible
✅ Header con navegación
✅ Formularios para CV y Vacante
✅ Footer con tecnologías
✅ Botón de ayuda flotante
✅ Diseño premium 2025 (dorado/azul oscuro)
```

### 13.3 Verificar comunicación con backend:
```
1. Presiona F12 (DevTools)
2. Ve a la pestaña: Network
3. Recarga la página
4. Deberías ver las peticiones sin errores de CORS
```

**✅ Frontend funcionando!**

---

## **PASO 14: PRUEBA FUNCIONAL COMPLETA**

### 14.1 Preparar archivos de prueba:
```
📄 Un CV en PDF (puede ser cualquiera)
📝 Una descripción de vacante (copia de cualquier bolsa de trabajo)
```

### 14.2 Realizar prueba:
```
1. Abre: https://iagentek.com.mx

2. En "Descripción de la Vacante":
   - Pega una descripción real
   - Ejemplo: Busco desarrollador Python con 3+ años...

3. En "CV del Candidato":
   - Click "Seleccionar PDF o arrastra aquí"
   - Sube tu PDF de prueba
   
4. Click: "🎯 Analizar Afinidad"

5. Espera 15-30 segundos...

6. Verifica que aparezca:
   ✅ Score Final (ej: 87%)
   ✅ Texto descriptivo (ej: "¡Excelente! Altamente compatible")
   ✅ 3 métodos de análisis:
      - Coincidencia Semántica
      - Coincidencia de Habilidades
      - Años de Experiencia
   ✅ Recomendaciones
   ✅ Perfil completo del candidato:
      - Información de contacto
      - Enlaces (LinkedIn, GitHub, etc)
      - Resumen Ejecutivo (generado por IA)
      - Habilidades por categoría
      - Experiencia laboral
      - Educación
      - Idiomas y certificaciones
```

### 14.3 Verificar en Supabase:
```
1. Abre tu dashboard de Supabase
2. Ve a: Table Editor
3. Verifica las tablas:
   
   talentmatcher_cvs:
   ✅ Debe tener 1 nuevo registro con el CV

   talentmatcher_vacantes:
   ✅ Debe tener 1 nuevo registro con la vacante

   talentmatcher_matches:
   ✅ Debe tener 1 nuevo registro con el resultado
```

**🎉 ¡TODO FUNCIONA! ¡PRODUCCIÓN EXITOSA!**

---

# 🎯 **PASO 15: MONITOREO Y MANTENIMIENTO**

## **Monitoreo en Portainer:**

```
Dashboard Principal:
├── Estado del stack (running/stopped)
├── Uso de CPU y RAM
├── Logs en tiempo real
└── Health checks automáticos

Quick Actions:
├── Restart container (si algo falla)
├── Stop/Start (para mantenimiento)
└── View stats (métricas de rendimiento)
```

## **Revisar logs:**

```
Desde Portainer:
1. Stacks → iagentek-talent-matcher
2. Click en contenedor
3. Logs → Ver últimos 100 logs

Desde SSH (si tienes acceso):
docker logs iagentek_talent_matcher_backend --tail 100 -f
```

## **Actualizaciones futuras:**

### Para actualizar el backend:
```
1. En Portainer: Stacks → iagentek-talent-matcher
2. Click: "Editor"
3. Haz los cambios necesarios
4. Click: "Update the stack"
5. ✅ Re-pull image and redeploy
6. Click: "Update"
```

### Para actualizar el frontend:
```
1. Haz cambios en tu código
2. cd frontend
3. npm run build -- --configuration production
4. Sube los nuevos archivos a Hostinger (FTP)
5. Sobreescribe los archivos antiguos
6. Listo!
```

---

# 🔧 **TROUBLESHOOTING (Si algo falla)**

## ❌ **Backend no responde**

```bash
# Ver logs en Portainer:
Stacks → iagentek-talent-matcher → Logs

# O desde SSH:
docker ps | grep iagentek
docker logs iagentek_talent_matcher_backend --tail 100

# Reiniciar:
docker restart iagentek_talent_matcher_backend
```

## ❌ **Error CORS**

```
Causa: ALLOWED_ORIGINS mal configurado
Solución:
1. Portainer → Stacks → iagentek-talent-matcher
2. Editor
3. Verifica la variable:
   ALLOWED_ORIGINS=https://iagentek.com.mx,https://www.iagentek.com.mx
4. Update the stack
```

## ❌ **502 Bad Gateway**

```
Causas posibles:
1. Backend no está running
   → Verificar en Portainer

2. Traefik no encuentra el servicio
   → Verificar labels en docker-compose.yml
   → Verificar que la red "web" exista

3. Firewall bloqueando puerto 8100
   → Verificar firewall del VPS
```

## ❌ **Frontend carga pero no funciona el análisis**

```
1. Presiona F12
2. Ve a Console
3. Busca errores de CORS o de API
4. Verifica que environment.prod.ts tenga la URL correcta
5. Verifica que ALLOWED_ORIGINS incluya tu dominio
```

## ❌ **OpenAI API Error**

```
Causa: API Key inválida o sin créditos
Solución:
1. Ve a: https://platform.openai.com/
2. Verifica tu API key
3. Verifica que tengas créditos ($5 mínimo recomendado)
4. Actualiza la variable en Portainer
```

---

# 📊 **CHECKLIST FINAL**

## **DNS:**
- [ ] iagentek.com.mx → IP del VPS (verificado en dnschecker.org)
- [ ] www.iagentek.com.mx → IP del VPS
- [ ] api.iagentek.com.mx → IP del VPS

## **Supabase:**
- [ ] Tablas creadas (talentmatcher_cvs, talentmatcher_vacantes, talentmatcher_matches)
- [ ] Bucket de storage creado (TalentMatcher_cvs)
- [ ] Funciones SQL ejecutadas
- [ ] Credenciales copiadas

## **Frontend (Hostinger):**
- [ ] Build completado (npm run build)
- [ ] Archivos subidos a public_html/
- [ ] .htaccess incluido
- [ ] environment.prod.ts con URL correcta del backend
- [ ] Sitio carga en https://iagentek.com.mx

## **Backend (VPS + Portainer):**
- [ ] docker-compose.yml con labels de Traefik correctos
- [ ] .env.production con todas las variables
- [ ] Stack creado en Portainer
- [ ] Variables de entorno configuradas
- [ ] Contenedor running (verde)
- [ ] Health check OK
- [ ] API responde en https://api.iagentek.com.mx/
- [ ] /docs no accesible (404)
- [ ] HTTPS funcionando (candado verde)

## **Integración:**
- [ ] Frontend carga correctamente
- [ ] No hay errores de CORS en F12 Console
- [ ] Análisis de CV funciona
- [ ] Score se muestra correctamente
- [ ] Perfil del candidato se muestra
- [ ] Datos se guardan en Supabase

## **Seguridad:**
- [ ] /docs no accesible en producción
- [ ] CORS configurado correctamente
- [ ] Variables de entorno no expuestas en frontend
- [ ] Logs sin información sensible
- [ ] HTTPS funcionando

---

# 🎉 **¡PRODUCCIÓN EXITOSA!**

## **Tu aplicación está ahora en:**

```
╔══════════════════════════════════════════════╗
║                                              ║
║  🌐 Frontend:  https://iagentek.com.mx       ║
║                                              ║
║  🔧 Backend:   https://api.iagentek.com.mx   ║
║                                              ║
║  🗄️ Database:  Supabase                      ║
║                                              ║
║  🤖 IA:        OpenAI GPT-4o + GPT-3.5       ║
║                                              ║
╚══════════════════════════════════════════════╝
```

---

## **💰 Costos Mensuales Estimados:**

```
┌────────────────────────────────────────┐
│ VPS (ya lo tienes)       $X/mes        │
│ Hostinger (ya lo tienes) $X/mes        │
│ Supabase Free Tier       $0/mes        │
│ OpenAI API               $2-10/mes     │
│                                        │
│ Total Extra:             ~$2-10/mes    │
└────────────────────────────────────────┘

💡 Nota: El costo de OpenAI depende del uso
   - ~100 análisis/mes = $5
   - Con $10 tienes para todo el mes sin problema
```

---

## **🎯 Características en Producción:**

```
✅ Análisis de CV con IA avanzada
✅ GPT-4o Vision para imágenes
✅ Matching inteligente y flexible
✅ Scores balanceados y realistas
✅ Extracción de URLs (GitHub, portfolios)
✅ Resumen ejecutivo generado por IA
✅ Perfil completo del candidato
✅ Persistencia en Supabase
✅ Diseño premium responsivo
✅ HTTPS seguro
✅ Logs sanitizados
✅ Variables de entorno protegidas
```

---

## **📞 Soporte:**

```
📧 Email: azull.samael@gmail.com
🌐 Website: iagentek.com
🔍 Logs: docker logs iagentek_talent_matcher_backend
📊 Portainer: iagentekportainer.iagentek.com.mx
```

---

## **🚀 ¡Felicidades!**

Tu proyecto **IAgentek Talent Matcher** está ahora en **PRODUCCIÓN** y listo para ayudar a empresas a encontrar al candidato perfecto con el poder de la **Inteligencia Artificial**.

**Desarrollado por Samael Hernández**  
Con seguridad enterprise y tecnología de vanguardia 2025 ✨

---

**¡A conquistar el mundo del reclutamiento con IA!** 🚀🤖💼

