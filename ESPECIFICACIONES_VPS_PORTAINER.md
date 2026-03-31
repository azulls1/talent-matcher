# 🖥️ ESPECIFICACIONES Y CONFIGURACIÓN DEL VPS CON PORTAINER

## 📋 **RESUMEN GENERAL**

**Infraestructura:** VPS con Docker Swarm + Portainer  
**Gestión:** Portainer como interfaz gráfica  
**Reverse Proxy:** Traefik con Let's Encrypt (SSL automático)  
**Arquitectura:** Cloud-native, microservicios en contenedores

---

## 🐳 **SERVICIOS DESPLEGADOS (STACKS)**

### **Stacks Activos en Portainer:**

| Stack | Descripción | Estado | URL/Dominio |
|-------|-------------|--------|-------------|
| **portainer** | Panel de administración Docker | ✅ Running | `https://iagentekportainer.iagentek.com.mx` |
| **traefik** | Reverse Proxy + Load Balancer + SSL | ✅ Running | Maneja todos los dominios |
| **supabase** | Base de datos PostgreSQL + pgvector + Storage | ✅ Running | `https://iagenteksupabase.iagentek.com.mx` |
| **talent-matcher** | Backend API de IAgentek Talent Matcher | ✅ Running | `https://api.talentmatcher.iagentek.com.mx` |
| **postgres** | PostgreSQL adicional (si es necesario) | ✅ Running | Interno |
| **minio** | Almacenamiento de objetos S3-compatible | ✅ Running | Interno |
| **nocodb** | Base de datos como hoja de cálculo | ✅ Running | (si está configurado) |
| **n8n** | Automatización de workflows | ✅ Running | (si está configurado) |
| **odoo** | ERP/CRM (si está instalado) | ✅ Running | (si está configurado) |
| **monitor** | Sistema de monitoreo | ✅ Running | Interno |

---

## 🔧 **CONFIGURACIÓN DEL STACK: TALENT-MATCHER**

### **Contenedor:**
- **Nombre:** `iagentek-backend`
- **Imagen:** `iagentek/talent-matcher-backend:latest`
- **Base Image:** `python:3.13-slim`
- **Puerto interno:** `8000`
- **Puerto externo:** `443` (vía Traefik)

### **Recursos Asignados:**
```yaml
CPU:
  Máximo: 2 cores
  Mínimo: 0.5 cores

Memoria:
  Máximo: 2 GB (2048M)
  Mínimo: 512 MB (512M)
```

### **Variables de Entorno:**
```env
# Supabase
SUPABASE_URL=https://iagenteksupabase.iagentek.com.mx
SUPABASE_ANON_KEY=YOUR_SUPABASE_KEY_HERE
SUPABASE_SERVICE_KEY=YOUR_SUPABASE_KEY_HERE
DATABASE_URL=postgresql://postgres:YOUR_DB_PASSWORD@iagenteksupabase.iagentek.com.mx:5432/postgres
STORAGE_BUCKET_NAME=TalentMatcher_cvs

# OpenAI
OPENAI_API_KEY=sk-proj-YOUR_OPENAI_API_KEY_HERE

# Aplicación
ENVIRONMENT=production
PORT=8100
ALLOWED_ORIGINS=https://talentmatcher.iagentek.com.mx
MAX_FILE_SIZE_MB=10
```

### **Health Check:**
```yaml
Test: ["CMD", "curl", "-f", "http://localhost:8000/"]
Interval: 30 segundos
Timeout: 10 segundos
Retries: 3
Start Period: 40 segundos
```

---

## 🌐 **REDES DOCKER**

### **Red Principal:**
- **Nombre:** `traefik_default`
- **Tipo:** External overlay network (Docker Swarm)
- **Propósito:** Red compartida donde todos los servicios se comunican

### **Red Secundaria (si existe):**
- **Nombre:** `iagenteknet`
- **Tipo:** External overlay network
- **Propósito:** Red interna para servicios IAgentek

**Configuración de red en talent-matcher:**
```yaml
networks:
  traefik_default:
    external: true
```

---

## 🔒 **TRAEFIK - REVERSE PROXY Y SSL**

### **Funcionalidades:**
- ✅ **Reverse Proxy** - Enruta tráfico a contenedores según dominio
- ✅ **SSL/TLS Automático** - Certificados Let's Encrypt
- ✅ **Load Balancing** - Distribuye carga entre réplicas
- ✅ **HTTP → HTTPS Redirect** - Redirección automática
- ✅ **CORS** - Headers configurados por servicio

### **Configuración para talent-matcher:**
```yaml
Labels de Traefik:
  - traefik.enable=true
  - traefik.http.routers.iagentek-backend.rule=Host(`api.talentmatcher.iagentek.com.mx`)
  - traefik.http.routers.iagentek-backend.entrypoints=websecure
  - traefik.http.routers.iagentek-backend.tls.certresolver=letsencryptresolver
  - traefik.http.services.iagentek-backend.loadbalancer.server.port=8100
  - traefik.http.middlewares.iagentek-cors.headers.accesscontrolalloworiginlist=https://talentmatcher.iagentek.com.mx
```

### **Dominios Manejados por Traefik:**
- `api.talentmatcher.iagentek.com.mx` → Backend API
- `iagentekportainer.iagentek.com.mx` → Portainer
- `iagenteksupabase.iagentek.com.mx` → Supabase Dashboard
- (Otros dominios configurados)

---

## 🗄️ **SUPABASE (SELF-HOSTED)**

### **Componentes:**
- **PostgreSQL 15** - Base de datos principal
- **pgvector** - Extensión para búsqueda vectorial
- **Storage** - Almacenamiento S3-compatible
- **Dashboard** - Interfaz web de administración
- **API REST** - Endpoints automáticos
- **Row Level Security (RLS)** - Políticas de seguridad

### **Tablas del Proyecto:**
```sql
- TalentMatcher_cvs          -- CVs almacenados
- TalentMatcher_vacantes      -- Descripciones de vacantes
- TalentMatcher_matches       -- Resultados de matching
- (Tablas adicionales según otros proyectos)
```

### **Bucket de Storage:**
- **Nombre:** `TalentMatcher_cvs`
- **Propósito:** Almacenar archivos PDF de CVs
- **RLS:** Políticas configuradas para acceso seguro

---

## 🔐 **SEGURIDAD IMPLEMENTADA**

### **1. CORS (Cross-Origin Resource Sharing):**
```yaml
Allowed Origins: https://talentmatcher.iagentek.com.mx
Allowed Methods: GET, POST, PUT, DELETE, OPTIONS
Max Age: 100 segundos
```

### **2. SSL/TLS:**
- ✅ Certificados Let's Encrypt automáticos
- ✅ Renovación automática cada 90 días
- ✅ HTTPS forzado (HTTP → HTTPS redirect)
- ✅ Certificados válidos para todos los dominios

### **3. Variables de Entorno:**
- ✅ Credenciales en variables de entorno (no en código)
- ✅ Keys protegidas en Portainer
- ✅ Sin exposición en logs

### **4. Health Checks:**
- ✅ Monitoreo continuo de servicios
- ✅ Reinicio automático si falla
- ✅ Alertas en Portainer

### **5. Documentación API:**
- ✅ `/docs` deshabilitado en producción (404)
- ✅ Solo `/` y `/health` públicos

---

## 📊 **MONITOREO Y GESTIÓN**

### **Portainer Dashboard:**
- ✅ Estado de todos los stacks
- ✅ Logs en tiempo real
- ✅ Uso de CPU/RAM por contenedor
- ✅ Health checks status
- ✅ Estadísticas de red
- ✅ Gestión de volúmenes

### **Comandos Útiles (desde SSH/PuTTY):**
```bash
# Ver todos los servicios
docker service ls

# Ver logs del backend
docker service logs talent-matcher_backend -f

# Ver estado detallado
docker service ps talent-matcher_backend

# Reiniciar servicio
docker service update --force talent-matcher_backend

# Ver uso de recursos
docker stats

# Ver redes
docker network ls

# Ver contenedores corriendo
docker ps
```

---

## 🏗️ **ARQUITECTURA DEL SISTEMA**

```
┌─────────────────────────────────────────────────────┐
│                    INTERNET                         │
└──────────────────┬──────────────────────────────────┘
                   │
                   ▼
        ┌──────────────────────┐
        │    TRAEFIK           │
        │  (Reverse Proxy)     │
        │  + SSL/TLS           │
        └──────┬────────────┬──┘
               │            │
               │            │
    ┌──────────▼──┐    ┌───▼──────────────┐
    │  PORTAINER  │    │  TALENT-MATCHER  │
    │  Dashboard  │    │   Backend API     │
    │             │    │   (FastAPI)      │
    └─────────────┘    └────────┬─────────┘
                                 │
                                 │
                    ┌────────────▼─────────────┐
                    │      SUPABASE            │
                    │  ┌────────────────────┐ │
                    │  │  PostgreSQL 15     │ │
                    │  │  + pgvector        │ │
                    │  └────────────────────┘ │
                    │  ┌────────────────────┐ │
                    │  │  Storage (S3)       │ │
                    │  └────────────────────┘ │
                    └──────────────────────────┘
```

---

## 💾 **ALMACENAMIENTO**

### **Volúmenes Docker:**
- ✅ Volúmenes persistentes para PostgreSQL
- ✅ Volúmenes para Supabase Storage
- ✅ Volúmenes para MinIO (si está configurado)
- ✅ Configuración persistente en `/var/lib/docker/volumes`

### **Backups (recomendado configurar):**
```bash
# Backup manual de PostgreSQL
docker exec supabase-postgres pg_dump -U postgres dbname > backup.sql

# Backup de volúmenes
docker volume ls
docker run --rm -v nombre_volumen:/data -v $(pwd):/backup alpine tar czf /backup/backup.tar.gz /data
```

---

## ⚙️ **CONFIGURACIÓN DEL BACKEND**

### **Dockerfile (Construcción de Imagen):**
```dockerfile
FROM python:3.13-slim
WORKDIR /app
RUN apt-get update && apt-get install -y gcc g++ postgresql-client curl
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
USER nonroot
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### **Dependencias Principales:**
- FastAPI 0.109.0
- OpenAI (GPT-4o, GPT-3.5, Embeddings)
- Supabase Client
- PyPDF2 + pdfplumber
- BeautifulSoup4 + aiohttp
- Rapidfuzz
- Uvicorn

---

## 🔄 **PROCESO DE DESPLIEGUE**

### **1. Construcción de Imagen:**
```bash
# Desde el VPS
cd /root/iagentek-talent-matcher
docker build -t iagentek/talent-matcher-backend:latest ./backend
```

### **2. Despliegue en Portainer:**
- Crear stack: `talent-matcher`
- Pegar docker-compose.yml
- Configurar variables de entorno
- Deploy

### **3. Traefik Detecta Automáticamente:**
- Lee labels del contenedor
- Configura SSL automáticamente
- Enruta tráfico al puerto 8100

---

## 📈 **RENDIMIENTO Y ESCALABILIDAD**

### **Límites Actuales:**
- **CPU:** Máx 2 cores, Min 0.5 cores
- **RAM:** Máx 2 GB, Min 512 MB
- **Replicas:** 1 (modo single instance)

### **Escalabilidad Futura:**
```yaml
# Para escalar horizontalmente:
deploy:
  replicas: 3  # 3 instancias
  # Traefik hará load balancing automático
```

---

## 🌍 **DOMINIOS Y DNS**

### **Configuración DNS (Hostinger):**
```
Tipo A:
  api.talentmatcher → IP_VPS
  iagentekportainer → IP_VPS
  iagenteksupabase → IP_VPS
```

### **Verificación DNS:**
```bash
# Verificar propagación
nslookup api.talentmatcher.iagentek.com.mx

# Debe apuntar a la IP de tu VPS
```

---

## 🔐 **CREDENCIALES Y ACCESOS**

### **Portainer:**
- **URL:** `https://iagentekportainer.iagentek.com.mx`
- **Usuario:** `admin`
- **Password:** `iagentek_123`

### **Supabase:**
- **URL Dashboard:** `https://iagenteksupabase.iagentek.com.mx`
- **Database:** PostgreSQL en puerto 5432
- **Password:** `YOUR_DB_PASSWORD`

### **Backend API:**
- **URL:** `https://api.talentmatcher.iagentek.com.mx`
- **Health:** `https://api.talentmatcher.iagentek.com.mx/`
- **Docs:** Deshabilitado en producción (404)

---

## 🛠️ **HERRAMIENTAS Y SERVICIOS ADICIONALES**

### **Stacks Mencionados (si están activos):**

1. **MinIO:**
   - Almacenamiento de objetos S3-compatible
   - Alternativa a AWS S3
   - UI web de administración

2. **NoCodeDB:**
   - Base de datos como hoja de cálculo
   - Interfaz tipo Airtable
   - Para gestión de datos visual

3. **n8n:**
   - Automatización de workflows
   - Integraciones entre servicios
   - Workflows visuales

4. **Odoo:**
   - ERP/CRM completo
   - Gestión empresarial
   - Múltiples módulos

5. **Monitor:**
   - Sistema de monitoreo
   - Métricas de servicios
   - Alertas y notificaciones

---

## 📋 **CHECKLIST DE VERIFICACIÓN**

### **Infraestructura:**
- ✅ Portainer corriendo y accesible
- ✅ Traefik corriendo y gestionando dominios
- ✅ Supabase corriendo con PostgreSQL + pgvector
- ✅ Stack talent-matcher desplegado
- ✅ Redes Docker configuradas correctamente
- ✅ SSL/TLS funcionando en todos los dominios

### **Backend:**
- ✅ API responde en `/`
- ✅ Health check pasando
- ✅ Logs sin errores críticos
- ✅ Variables de entorno configuradas
- ✅ Conexión a Supabase funcionando
- ✅ OpenAI API funcionando

### **Seguridad:**
- ✅ CORS configurado correctamente
- ✅ `/docs` deshabilitado en producción
- ✅ HTTPS forzado
- ✅ Certificados SSL válidos
- ✅ Variables de entorno protegidas

---

## 💡 **CARACTERÍSTICAS DESTACADAS**

### **Ventajas de esta Arquitectura:**

1. **Escalabilidad:**
   - Fácil agregar más réplicas
   - Load balancing automático
   - Recursos ajustables por servicio

2. **Gestión Visual:**
   - Portainer facilita gestión sin comandos
   - Monitoreo en tiempo real
   - Logs accesibles desde UI

3. **SSL Automático:**
   - Traefik gestiona certificados
   - Renovación automática
   - Sin configuración manual

4. **Aislamiento:**
   - Cada servicio en su contenedor
   - Redes separadas si es necesario
   - Recursos independientes

5. **Resiliencia:**
   - Health checks automáticos
   - Reinicio automático en fallos
   - Persistencia de datos en volúmenes

---

## 📞 **ACCESOS RÁPIDOS**

```
Portainer:    https://iagentekportainer.iagentek.com.mx
Backend API:  https://api.talentmatcher.iagentek.com.mx
Supabase:     https://iagenteksupabase.iagentek.com.mx
Frontend:     https://talentmatcher.iagentek.com.mx (Hostinger)
```

---

## 🔄 **COMANDOS DE MANTENIMIENTO**

```bash
# Ver todos los servicios
docker service ls

# Ver logs en tiempo real
docker service logs talent-matcher_backend -f

# Reiniciar servicio
docker service update --force talent-matcher_backend

# Ver recursos
docker stats

# Ver detalles de red
docker network inspect traefik_default

# Ver volúmenes
docker volume ls

# Backup rápido de BD
docker exec supabase-postgres pg_dump -U postgres postgres > backup_$(date +%Y%m%d).sql
```

---

## 📊 **RESUMEN TÉCNICO**

```
┌────────────────────────────────────────────────────────┐
│ VPS CONFIGURACIÓN                                      │
├────────────────────────────────────────────────────────┤
│ OS:                    Linux (Ubuntu/Debian)          │
│ Docker:                Docker Swarm Mode               │
│ Gestión:               Portainer                       │
│ Reverse Proxy:         Traefik                        │
│ SSL:                   Let's Encrypt (auto)           │
│ Base de Datos:         Supabase (PostgreSQL + pgvector)│
│ Storage:               Supabase Storage + MinIO        │
│                                                        │
│ STACKS ACTIVOS:                                        │
│ • portainer            • traefik                       │
│ • supabase             • talent-matcher                │
│ • postgres             • minio                         │
│ • nocodb               • n8n                           │
│ • odoo                 • monitor                       │
│                                                        │
│ REDES:                                                 │
│ • traefik_default      (principal)                     │
│ • iagenteknet          (interna)                       │
│                                                        │
│ RECURSOS BACKEND:                                      │
│ • CPU:     0.5 - 2 cores                              │
│ • RAM:     512 MB - 2 GB                              │
│ • Storage: Persistente en volúmenes                    │
└────────────────────────────────────────────────────────┘
```

---

**Configuración realizada para IAgentek Talent Matcher**  
**Fecha:** 2025  
**Arquitectura:** Cloud-native, microservicios, containerizada

