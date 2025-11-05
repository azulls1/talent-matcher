# 🚀 GUÍA GENÉRICA: DESPLEGAR PROYECTO EN PORTAINER
## **Plantilla Replicable para Cualquier Proyecto**

Esta guía te permite replicar el proceso de despliegue completo en Portainer para **cualquier nuevo proyecto**. Sigue estos pasos en orden.

---

## 🔑 **INFORMACIÓN SENSIBLE DE REFERENCIA RÁPIDA**

### **⚠️ ACCESOS Y CREDENCIALES DEL VPS**

```
┌─────────────────────────────────────────────────────────┐
│ VPS / SERVIDOR                                           │
├─────────────────────────────────────────────────────────┤
│ IP VPS:        [TU_IP_VPS]                              │
│ Usuario SSH:   root                                      │
│ Puerto SSH:    22                                        │
│                                                          │
│ Directorio base proyectos: /root/                       │
│                                                          │
│ Ejemplos:                                                │
│   /root/talent-matcher/                                 │
│   /root/mi-proyecto-api/                                │
│   /root/blog-backend/                                   │
└─────────────────────────────────────────────────────────┘
```

---

### **🐋 PORTAINER - CONFIGURACIÓN ESPECÍFICA**

```
┌─────────────────────────────────────────────────────────┐
│ PORTAINER                                                │
├─────────────────────────────────────────────────────────┤
│ URL:           https://iagentekportainer.iagentek.com.mx│
│ Usuario:       admin                                     │
│ Password:      iagentek_123                              │
│                                                          │
│ Environment:   primary                                   │
│ Tipo:          Docker Swarm Mode                        │
│                                                          │
│ Stacks existentes:                                      │
│   • portainer   • traefik   • supabase                  │
│   • talent-matcher (tu proyecto)                        │
│   • minio       • nocodb   • n8n                        │
│   • odoo        • postgres  • monitor                   │
└─────────────────────────────────────────────────────────┘
```

---

### **🌐 REDES DOCKER - NOMBRES EXACTOS**

```
┌─────────────────────────────────────────────────────────┐
│ REDES DISPONIBLES EN TU VPS                             │
├─────────────────────────────────────────────────────────┤
│                                                          │
│ 1. traefik_default                                      │
│    └─ Tipo: External overlay (Docker Swarm)            │
│    └─ Propósito: Red principal para todos los servicios │
│    └─ Usar en: Todos los stacks nuevos                  │
│                                                          │
│ 2. iagenteknet                                          │
│    └─ Tipo: External overlay (Docker Swarm)             │
│    └─ Propósito: Red interna IAgentek (opcional)         │
│    └─ Usar en: Servicios que solo se comunican entre sí│
│                                                          │
│ ✅ RECOMENDACIÓN:                                        │
│    Usa SIEMPRE: traefik_default                         │
│    (Es la red estándar que Traefik espera)              │
│                                                          │
│ 📝 Verificar redes:                                     │
│    docker network ls                                     │
│                                                          │
│ 📝 Crear red (si no existe):                            │
│    docker network create traefik_default                │
└─────────────────────────────────────────────────────────┘
```

---

### **🔒 TRAEFIK - CONFIGURACIÓN SSL**

```
┌─────────────────────────────────────────────────────────┐
│ TRAEFIK (Reverse Proxy + SSL)                           │
├─────────────────────────────────────────────────────────┤
│ Stack name:      traefik                                 │
│ Entrypoint HTTP: web                                     │
│ Entrypoint HTTPS: websecure                              │
│                                                          │
│ Cert Resolver:   letsencryptresolver                    │
│                                  (antes: letsencrypt)   │
│                                                          │
│ SSL Provider:    Let's Encrypt                          │
│ Renovación:      Automática cada 90 días                │
│                                                          │
│ ⚠️ Labels importantes para Traefik:                    │
│                                                          │
│   traefik.enable=true                                    │
│   traefik.http.routers.[nombre].entrypoints=websecure   │
│   traefik.http.routers.[nombre].tls.certresolver=       │
│                        letsencryptresolver              │
│                                                          │
│ 📝 Verificar Traefik corriendo:                          │
│    docker service ls | grep traefik                    │
└─────────────────────────────────────────────────────────┘
```

---

### **🗄️ SUPABASE - CREDENCIALES Y CONFIGURACIÓN**

```
┌─────────────────────────────────────────────────────────┐
│ SUPABASE (Self-hosted en VPS)                           │
├─────────────────────────────────────────────────────────┤
│ Dashboard URL:  https://iagenteksupabase.iagentek.com.mx│
│                                                          │
│ Credenciales BD:                                         │
│   Host:     iagenteksupabase.iagentek.com.mx           │
│   Puerto:   5432                                         │
│   User:     postgres                                     │
│   Password: YOUR_DB_PASSWORD                                 │
│   DB:       postgres                                     │
│                                                          │
│ Connection String:                                       │
│   postgresql://postgres:YOUR_DB_PASSWORD@                   │
│   iagenteksupabase.iagentek.com.mx:5432/postgres        │
│                                                          │
│ API Keys:                                                │
│   ANON_KEY: YOUR_SUPABASE_KEY_HERE    │
│   (Completo en CREDENCIALES.md)                         │
│                                                          │
│ Stack name:  supabase                                    │
│ Network:     traefik_default                             │
└─────────────────────────────────────────────────────────┘
```

---

### **🔧 CONFIGURACIÓN TÍPICA DE STACKS**

```
┌─────────────────────────────────────────────────────────┐
│ EJEMPLOS DE CONFIGURACIÓN                               │
├─────────────────────────────────────────────────────────┤
│                                                          │
│ STACK: talent-matcher                                    │
│   Image:    iagentek/talent-matcher-backend:latest      │
│   Network:  traefik_default                             │
│   Domain:   api.talentmatcher.iagentek.com.mx           │
│   Port:     8000                                        │
│                                                          │
│ PATRÓN PARA NUEVOS PROYECTOS:                           │
│   Stack:    [nombre-proyecto]                            │
│   Image:    iagentek/[nombre-proyecto]:latest           │
│   Network:  traefik_default                            │
│   Domain:   api.[nombre-proyecto].iagentek.com.mx       │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

### **📝 NOMENCLATURA ESTÁNDAR**

```
┌─────────────────────────────────────────────────────────┐
│ CONVENCIONES DE NOMBRES                                 │
├─────────────────────────────────────────────────────────┤
│                                                          │
│ Directorio VPS:    /root/[nombre-proyecto]              │
│                    Ej: /root/blog-api                   │
│                                                          │
│ Imagen Docker:     [usuario]/[nombre-proyecto]:latest   │
│                    Ej: iagentek/blog-api:latest         │
│                                                          │
│ Stack Portainer:   [nombre-proyecto]                   │
│                    Ej: blog-api                        │
│                                                          │
│ Container name:    [nombre-proyecto]-backend            │
│                    Ej: blog-api-backend                │
│                                                          │
│ Domain backend:    api.[nombre].iagentek.com.mx         │
│                    Ej: api.blog.iagentek.com.mx        │
│                                                          │
│ Traefik router:    [nombre-proyecto]                   │
│                    Ej: blog-api                        │
│                                                          │
│ Network:           traefik_default                      │
│                    (SIEMPRE el mismo)                   │
└─────────────────────────────────────────────────────────┘
```

---

### **⚡ COMANDOS RÁPIDOS DE REFERENCIA**

```bash
# ┌──────────────────────────────────────────────────────┐
# │ VERIFICACIONES RÁPIDAS                                │
# └──────────────────────────────────────────────────────┘

# Ver todos los servicios
docker service ls

# Ver contenedores corriendo
docker ps

# Ver redes disponibles
docker network ls

# Ver imágenes disponibles
docker images | grep iagentek

# Ver logs de un servicio
docker service logs [stack-name]_[service-name] -f

# ┌──────────────────────────────────────────────────────┐
# │ GESTIÓN DE STACKS                                     │
# └──────────────────────────────────────────────────────┘

# Reiniciar un servicio
docker service update --force [stack-name]_[service-name]

# Ver estado detallado
docker service ps [stack-name]_[service-name]

# Escalar servicio (ej: 3 réplicas)
docker service scale [stack-name]_[service-name]=3

# ┌──────────────────────────────────────────────────────┐
# │ REDES                                                 │
# └──────────────────────────────────────────────────────┘

# Ver detalles de una red
docker network inspect traefik_default

# Crear red (si no existe)
docker network create traefik_default

# ┌──────────────────────────────────────────────────────┐
# │ IMÁGENES                                              │
# └──────────────────────────────────────────────────────┘

# Construir imagen
docker build -t iagentek/[nombre]:latest .

# Ver imágenes
docker images

# Eliminar imagen
docker rmi iagentek/[nombre]:latest

# ┌──────────────────────────────────────────────────────┐
# │ RECURSOS                                              │
# └──────────────────────────────────────────────────────┘

# Ver uso de recursos en tiempo real
docker stats

# Ver uso de un contenedor específico
docker stats [container-name]
```

---

### **🌐 URLS Y DOMINIOS ACTUALES**

```
┌─────────────────────────────────────────────────────────┐
│ SERVICIOS DESPLEGADOS                                   │
├─────────────────────────────────────────────────────────┤
│                                                          │
│ Portainer:                                               │
│   https://iagentekportainer.iagentek.com.mx            │
│                                                          │
│ Supabase:                                                │
│   https://iagenteksupabase.iagentek.com.mx             │
│                                                          │
│ Talent Matcher API:                                     │
│   https://api.talentmatcher.iagentek.com.mx            │
│   https://apitalentmatcher.iagentek.com.mx             │
│                                                          │
│ Talent Matcher Frontend:                                │
│   https://talentmatcher.iagentek.com.mx                │
│   (Hostinger)                                           │
│                                                          │
│ PATRÓN PARA NUEVOS:                                     │
│   https://api.[nombre-proyecto].iagentek.com.mx        │
└─────────────────────────────────────────────────────────┘
```

---

### **📊 RECURSOS Y LÍMITES ESTÁNDAR**

```
┌─────────────────────────────────────────────────────────┐
│ CONFIGURACIÓN TÍPICA DE RECURSOS                        │
├─────────────────────────────────────────────────────────┤
│                                                          │
│ CPU:                                                    │
│   Límite máximo:  2 cores                               │
│   Reserva mínima:  0.5 cores                            │
│                                                          │
│ Memoria:                                                │
│   Límite máximo:  2 GB (2048M)                          │
│   Reserva mínima: 512 MB                                │
│                                                          │
│ Replicas:                                               │
│   Desarrollo:     1                                     │
│   Producción:     1-3 (según necesidad)                 │
│                                                          │
│ Health Check:                                           │
│   Interval:       30 segundos                           │
│   Timeout:        10 segundos                           │
│   Retries:        3                                     │
│   Start Period:   40 segundos                           │
└─────────────────────────────────────────────────────────┘
```

---

### **🔐 VARIABLES DE ENTORNO ESTÁNDAR**

```
┌─────────────────────────────────────────────────────────┐
│ PLANTILLA DE VARIABLES COMUNES                          │
├─────────────────────────────────────────────────────────┤
│                                                          │
│ # Entorno                                               │
│ ENVIRONMENT=production                                   │
│ PORT=8000                                               │
│                                                          │
│ # Supabase (si usas)                                    │
│ SUPABASE_URL=https://iagenteksupabase.iagentek.com.mx  │
│ SUPABASE_ANON_KEY=[tu_anon_key]                        │
│ SUPABASE_SERVICE_KEY=[tu_service_key]                   │
│ DATABASE_URL=postgresql://postgres:YOUR_DB_PASSWORD@       │
│           iagenteksupabase.iagentek.com.mx:5432/       │
│           postgres                                      │
│                                                          │
│ # CORS                                                  │
│ ALLOWED_ORIGINS=https://tudominio.com                  │
│                                                          │
│ # Otros servicios                                       │
│ OPENAI_API_KEY=[tu_key] (si aplica)                    │
│ JWT_SECRET=[tu_secret] (si aplica)                      │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

### **🎯 EJEMPLO COMPLETO: CONFIGURACIÓN RÁPIDA**

```yaml
# ┌──────────────────────────────────────────────────────┐
# │ PLANTILLA docker-compose.yml LISTA PARA USAR         │
# └──────────────────────────────────────────────────────┘

version: '3.8'

services:
  backend:
    image: iagentek/mi-proyecto:latest
    container_name: mi-proyecto-backend
    restart: unless-stopped
    networks:
      - traefik_default
    
    environment:
      - ENVIRONMENT=production
      - PORT=8000
      # Agrega tus variables aquí
    
    labels:
      - traefik.enable=true
      - traefik.http.routers.mi-proyecto.rule=Host(`api.miproyecto.iagentek.com.mx`)
      - traefik.http.routers.mi-proyecto.entrypoints=websecure
      - traefik.http.routers.mi-proyecto.tls.certresolver=letsencryptresolver
      - traefik.http.services.mi-proyecto.loadbalancer.server.port=8000
      - traefik.http.middlewares.mi-proyecto-cors.headers.accesscontrolalloworiginlist=https://miproyecto.iagentek.com.mx
      - traefik.http.routers.mi-proyecto.middlewares=mi-proyecto-cors@docker
    
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3
    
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

---

### **⚠️ PUNTOS CRÍTICOS A VERIFICAR**

```
✅ ANTES DE DESPLEGAR:

1. Red traefik_default existe:
   docker network ls | grep traefik_default

2. Traefik está corriendo:
   docker service ls | grep traefik

3. DNS propagado:
   nslookup api.tudominio.com

4. Imagen construida:
   docker images | grep tu-imagen

5. Variables de entorno completas:
   Revisa que no falte ninguna variable requerida

6. Labels de Traefik correctos:
   - certresolver: letsencryptresolver (no letsencrypt)
   - entrypoints: websecure (no web)
   - Dominio: debe coincidir EXACTAMENTE con DNS
```

---

## 📋 **ÍNDICE**

1. [Prerequisitos](#prerequisitos)
2. [Paso 1: Preparar Espacio en VPS](#paso-1-preparar-espacio-en-vps)
3. [Paso 2: Subir Archivos del Proyecto](#paso-2-subir-archivos-del-proyecto)
4. [Paso 3: Construir Imagen Docker](#paso-3-construir-imagen-docker)
5. [Paso 4: Configurar DNS en Hostinger](#paso-4-configurar-dns-en-hostinger)
6. [Paso 5: Crear Stack en Portainer](#paso-5-crear-stack-en-portainer)
7. [Paso 6: Configurar Variables de Entorno](#paso-6-configurar-variables-de-entorno)
7. [Paso 7: Desplegar y Verificar](#paso-7-desplegar-y-verificar)
8. [Troubleshooting](#troubleshooting)
9. [Plantillas Reutilizables](#plantillas-reutilizables)

---

## ✅ **PREREQUISITOS**

### **Lo que ya debes tener:**
- ✅ VPS con Docker Swarm configurado
- ✅ Portainer instalado y funcionando
- ✅ Traefik corriendo (reverse proxy)
- ✅ Acceso SSH al VPS (PuTTY o terminal)
- ✅ WinSCP instalado (o FileZilla)
- ✅ Cuenta Hostinger con dominio configurado
- ✅ Credenciales de servicios externos (APIs, databases, etc.)

### **Información que necesitas antes de empezar:**
```
Nombre del proyecto: _____________
Subdominio backend:  _____________ (ej: api.miproyecto.com)
Subdominio frontend: _____________ (ej: miproyecto.com)
Puerto interno:     _____________ (ej: 8000, 3000, 5000)
```

---

## 🔧 **PASO 1: PREPARAR ESPACIO EN VPS**

### **1.1 Conectar al VPS por SSH**

**Usando PuTTY:**
```
1. Abre PuTTY
2. Host Name: [IP_DE_TU_VPS]
3. Port: 22
4. Click: "Open"
5. Login: root
6. Password: [tu_contraseña]
```

**Usando Terminal (Mac/Linux):**
```bash
ssh root@[IP_DE_TU_VPS]
```

### **1.2 Crear Directorio del Proyecto**

```bash
# Estructura recomendada: /root/[nombre-proyecto]
# Ejemplo: /root/mi-proyecto-api

# Crear directorio
mkdir -p /root/mi-proyecto-api

# Entrar al directorio
cd /root/mi-proyecto-api

# Verificar ubicación
pwd
# Deberías ver: /root/mi-proyecto-api
```

**💡 Convención de nombres:**
- Usa minúsculas
- Separa palabras con guiones: `mi-proyecto-api`
- Evita espacios y caracteres especiales

---

## 📤 **PASO 2: SUBIR ARCHIVOS DEL PROYECTO**

### **Opción A: WinSCP (Recomendado - Más fácil)**

#### **2.1 Conectar WinSCP:**
```
1. Abre WinSCP
2. Nueva sesión:
   - Host name: [IP_DE_TU_VPS]
   - Username: root
   - Password: [tu_contraseña]
   - Port: 22
3. Click: "Login"
```

#### **2.2 Subir Archivos:**
```
Panel izquierdo (tu PC):
  → Navega a tu carpeta del proyecto
  → Ejemplo: C:\Users\...\MiProyecto\backend

Panel derecho (VPS):
  → Navega a: /root/mi-proyecto-api/

Acción:
  → Selecciona TODOS los archivos de tu proyecto
  → Arrastra del izquierdo al derecho
  → Espera a que termine la transferencia
```

#### **2.3 Verificar Archivos:**
```bash
# Desde PuTTY (mientras WinSCP transfiere)
cd /root/mi-proyecto-api
ls -la

# Deberías ver tus archivos:
# Dockerfile
# requirements.txt (o package.json)
# app/ (o src/)
# etc.
```

### **Opción B: SCP desde Terminal (PC)**

```powershell
# Desde PowerShell en Windows (en tu PC)
scp -r "C:\ruta\a\tu\proyecto\backend" root@[IP_VPS]:/root/mi-proyecto-api/
```

```bash
# Desde Terminal Mac/Linux (en tu PC)
scp -r /ruta/a/tu/proyecto/backend root@[IP_VPS]:/root/mi-proyecto-api/
```

### **Opción C: Git Clone (si está en GitHub)**

```bash
# Desde PuTTY
cd /root/mi-proyecto-api
git clone https://github.com/tu-usuario/tu-repo.git .
```

---

## 🐳 **PASO 3: CONSTRUIR IMAGEN DOCKER**

### **3.1 Verificar que existe Dockerfile**

```bash
# Desde PuTTY
cd /root/mi-proyecto-api
ls -la Dockerfile

# Si NO existe Dockerfile, necesitas crearlo primero
```

### **📝 Si NO tienes Dockerfile, ver sección "Plantillas Reutilizables"**

### **3.2 Construir la Imagen**

```bash
# Asegúrate de estar en el directorio correcto
cd /root/mi-proyecto-api

# Construir imagen (esto toma 3-10 minutos según el proyecto)
docker build -t tu-usuario/nombre-proyecto:latest .

# Ejemplo:
# docker build -t iagentek/mi-api:latest .
```

**💡 Convención de nombres de imagen:**
- Formato: `[usuario-empresa]/[nombre-proyecto]:latest`
- Ejemplos:
  - `iagentek/talent-matcher:latest`
  - `miempresa/mi-api:latest`
  - `samael/blog-backend:latest`

### **3.3 Verificar que la Imagen se Creó**

```bash
# Listar imágenes
docker images | grep tu-usuario

# Deberías ver algo como:
# tu-usuario/nombre-proyecto   latest   abc123def456   5 minutes ago   500MB
```

**⚠️ Si falla el build:**
- Revisa el error completo
- Verifica que el Dockerfile esté correcto
- Asegúrate de que todas las dependencias estén en requirements.txt/package.json

---

## 🌐 **PASO 4: CONFIGURAR DNS EN HOSTINGER**

### **4.1 Acceder a Hostinger**

```
1. Abre: https://hpanel.hostinger.com/
2. Login con tu cuenta
3. Ve a: Dominios
4. Click en tu dominio: ejemplo.com
5. Click: "Zona DNS" o "DNS"
```

### **4.2 Crear Registro DNS para Backend**

#### **⚠️ RESTRICCIONES Y LIMITACIONES DE HOSTINGER DNS:**

**✅ LO QUE SÍ PERMITE HOSTINGER:**

1. **Registros Tipo A:**
   - ✅ Crear múltiples subdominios tipo `A`
   - ✅ Apuntar a IPs externas (tu VPS)
   - ✅ Configurar TTL personalizado
   - ✅ Ejemplos permitidos:
     - `api.tudominio.com` → `192.168.1.100`
     - `admin.tudominio.com` → `192.168.1.100`
     - `staging.tudominio.com` → `192.168.1.100`

2. **Múltiples Subdominios:**
   - ✅ Puedes crear tantos como necesites
   - ✅ Todos pueden apuntar a la misma IP
   - ✅ Sin costo adicional

3. **Actualizaciones:**
   - ✅ Cambiar IP cuando quieras
   - ✅ Eliminar registros
   - ✅ Modificar TTL

**❌ LO QUE NO PERMITE HOSTINGER:**

1. **Wildcards (Solo en Planes Superiores):**
   ```
   ❌ *.tudominio.com → IP
   (Solo disponible en planes Premium/Enterprise)
   
   ✅ Solución: Crea cada subdominio manualmente:
   api.tudominio.com
   admin.tudominio.com
   www.tudominio.com
   ```

2. **CNAME hacia Dominios Externos (Limitado):**
   ```
   ❌ CNAME: api → otro-dominio.com
   (Solo funciona hacia dominios de Hostinger en planes básicos)
   
   ✅ Solución: Usa tipo A con IP directa
   ```

3. **Configuración DNS Avanzada:**
   ```
   ❌ SPF Records (para email)
   ❌ DKIM Records
   ❌ DMARC Records
   (Requieren plan superior o configurar desde otro DNS)
   ```

4. **Límites de TTL Mínimo:**
   ```
   ⚠️ TTL mínimo: 300 segundos (5 minutos)
   ⚠️ Recomendado: 3600 segundos (1 hora)
   ⚠️ No puedes usar TTL muy bajos (< 300)
   ```

5. **Propagación DNS:**
   ```
   ⏰ Tiempo típico: 5 minutos - 2 horas
   ⏰ Puede tardar hasta 24 horas en casos raros
   ⏰ Hostinger no tiene control sobre esto (es DNS global)
   ```

**💡 SOLUCIONES Y ALTERNATIVAS:**

1. **Si necesitas Wildcards:**
   - Considera Cloudflare (gratis) como DNS
   - O upgrade a plan Premium de Hostinger

2. **Si necesitas DNS Avanzado:**
   - Usa Cloudflare DNS (gratis y potente)
   - O configúralo desde otro proveedor DNS

3. **Para Verificar DNS:**
   ```
   Herramientas recomendadas:
   - https://dnschecker.org/ (ver propagación global)
   - https://www.whatsmydns.net/ (verificación rápida)
   - nslookup desde terminal
   ```

4. **Múltiples IPs para Load Balancing:**
   ```
   ✅ Hostinger SÍ permite múltiples registros A:
   api.tudominio.com → 192.168.1.100
   api.tudominio.com → 192.168.1.101
   (DNS rotará automáticamente)
   ```

#### **Agregar Registro Tipo A:**

```
En Hostinger → Zona DNS:

Click: "Agregar registro" o "Añadir registro"

Configurar:
┌─────────────────────────────────────────┐
│ Tipo:        A                          │
│ Nombre:      api.miproyecto             │
│ Apunta a:    [IP_DE_TU_VPS]             │
│ TTL:         3600 (1 hora)              │
└─────────────────────────────────────────┘

Click: "Guardar"
```

**💡 Nombres recomendados:**
- `api.miproyecto` → Para backend API
- `admin.miproyecto` → Para panel admin
- `staging.miproyecto` → Para ambiente de pruebas
- `www.miproyecto` → Para frontend (ya deberías tenerlo)

### **4.3 Esperar Propagación DNS**

```
⏰ Tiempo estimado: 5 minutos - 2 horas
   (A veces hasta 24 horas, pero normalmente <1 hora)

Verificar propagación:
→ https://dnschecker.org/
→ Busca: api.miproyecto.com
→ Debe mostrar tu IP_VPS en todos los servidores DNS
```

---

## 🐋 **PASO 5: CREAR STACK EN PORTAINER**

### **5.1 Acceder a Portainer**

```
1. Abre: https://iagentekportainer.iagentek.com.mx
   (o tu URL de Portainer)

2. Login:
   - Usuario: admin
   - Password: [tu_contraseña]

3. Seleccionar Environment:
   - Click en: "primary" (o tu environment)
```

### **5.2 Crear Nuevo Stack**

```
1. Menú lateral → Click: "Stacks"

2. Click: "+ Add stack" (botón verde arriba)

3. Configurar:
   ┌─────────────────────────────────────┐
   │ Name: mi-proyecto-api              │
   │                                     │
   │ Build method:                      │
   │   🔘 Web editor                    │
   │   ⚪ Upload                        │
   │   ⚪ Repository                    │
   └─────────────────────────────────────┘
```

**💡 Nombre del stack:**
- Usa minúsculas
- Separa con guiones
- Ejemplos: `mi-api`, `blog-backend`, `talent-matcher`

---

## 📝 **PASO 6: CONFIGURAR YAML DEL STACK**

### **6.1 Plantilla Base de docker-compose.yml**

**⚠️ CONFIGURACIÓN CRÍTICA DE PORTAINER:**

```
Red a usar:      traefik_default (SIEMPRE)
Cert Resolver:   letsencryptresolver (NO letsencrypt)
Entrypoint:      websecure (NO web)
Tipo de red:     external: true
```

Pega esto en el editor Web de Portainer y **personaliza** según tu proyecto:

```yaml
version: '3.8'

services:
  backend:
    image: tu-usuario/nombre-proyecto:latest
    
    container_name: mi-proyecto-backend
    
    restart: unless-stopped
    
    networks:
      - traefik_default
    
    environment:
      # ⚠️ REEMPLAZA ESTOS VALORES CON LOS TUYOS
      - ENVIRONMENT=production
      - PORT=8000
      - DATABASE_URL=postgresql://user:pass@host:5432/dbname
      # Agrega todas tus variables aquí
    
    labels:
      # Configuración Traefik
      - traefik.enable=true
      - traefik.http.routers.mi-proyecto.rule=Host(`api.miproyecto.com`)
      - traefik.http.routers.mi-proyecto.entrypoints=websecure
      - traefik.http.routers.mi-proyecto.tls.certresolver=letsencryptresolver
      - traefik.http.services.mi-proyecto.loadbalancer.server.port=8000
      
      # CORS (si tu frontend está en otro dominio)
      - traefik.http.middlewares.mi-proyecto-cors.headers.accesscontrolallowmethods=GET,POST,PUT,DELETE,OPTIONS
      - traefik.http.middlewares.mi-proyecto-cors.headers.accesscontrolalloworiginlist=https://miproyecto.com
      - traefik.http.middlewares.mi-proyecto-cors.headers.accesscontrolmaxage=100
      - traefik.http.middlewares.mi-proyecto-cors.headers.addvaryheader=true
      - traefik.http.routers.mi-proyecto.middlewares=mi-proyecto-cors@docker
    
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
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
    name: traefik_default
```

**⚠️ CRÍTICO - CONFIGURACIÓN DE RED:**
- **Nombre de red:** `traefik_default` (SIEMPRE)
- **Tipo:** `external: true` (NO crear nueva red)
- **Propósito:** Traefik gestiona SSL y routing en esta red
- **Verificar existe:** `docker network ls | grep traefik_default`

### **6.2 Personalizar la Plantilla**

**Para cada proyecto, cambia:**

1. **`image:`**
   ```yaml
   image: tu-usuario/nombre-proyecto:latest
   # Debe coincidir con el nombre que usaste en docker build
   ```

2. **`container_name:`**
   ```yaml
   container_name: mi-proyecto-backend
   # Nombre único, sin espacios
   ```

3. **`PORT=`** (si no es 8000):
   ```yaml
   - PORT=3000  # Node.js común
   - PORT=5000  # Flask común
   - PORT=8000  # FastAPI común
   ```

4. **Labels de Traefik:**
   ```yaml
   # Cambia estos valores:
   - traefik.http.routers.mi-proyecto.rule=Host(`api.miproyecto.com`)
   #                                                    ↑
   #                                    Tu subdominio configurado en DNS
   
   - traefik.http.services.mi-proyecto.loadbalancer.server.port=8000
   #                                                                    ↑
   #                                          Puerto interno de tu app
   ```

5. **CORS (si aplica):**
   ```yaml
   - traefik.http.middlewares.mi-proyecto-cors.headers.accesscontrolalloworiginlist=https://miproyecto.com
   #                                                                                        ↑
   #                                                              Dominio de tu frontend
   ```

6. **Health Check:**
   ```yaml
   # Si tu app tiene endpoint /health:
   test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
   
   # Si no tiene /health, usa / o el endpoint raíz:
   test: ["CMD", "curl", "-f", "http://localhost:8000/"]
   
   # Si no tiene curl en la imagen, omite el healthcheck
   ```

---

## 🔐 **PASO 6: CONFIGURAR VARIABLES DE ENTORNO**

### **6.1 En Portainer**

```
En la página de crear stack:

Scroll hacia abajo → "Environment variables"

Click: "Advanced mode"
(Esto cambia de formulario a cuadro de texto)
```

### **6.2 Plantilla de Variables**

Pega esto y **personaliza con tus valores reales**:

```
# ⚠️ REEMPLAZA TODOS LOS VALORES CON LOS TUYOS

# Base de Datos
DATABASE_URL=postgresql://usuario:password@host:5432/nombre_db

# APIs Externas
API_KEY_TU_SERVICIO=tu_api_key_aqui

# Configuración App
ENVIRONMENT=production
PORT=8000
ALLOWED_ORIGINS=https://tudominio.com

# Otras variables específicas de tu proyecto
OTRA_VAR=valor
```

**💡 Formato importante:**
- Una variable por línea
- Formato: `NOMBRE=valor` (sin espacios alrededor del =)
- Sin comillas (a menos que el valor tenga espacios)
- No dejar líneas en blanco entre variables

### **6.3 Variables Comunes por Tipo de Proyecto**

#### **FastAPI (Python):**
```
DATABASE_URL=postgresql://user:pass@host:5432/db
OPENAI_API_KEY=sk-...
SUPABASE_URL=https://...
SUPABASE_KEY=eyJ...
ENVIRONMENT=production
PORT=8000
ALLOWED_ORIGINS=https://tudominio.com
```

#### **Node.js/Express:**
```
DATABASE_URL=postgresql://user:pass@host:5432/db
NODE_ENV=production
PORT=3000
JWT_SECRET=tu_secret_key
CORS_ORIGIN=https://tudominio.com
```

#### **Flask (Python):**
```
DATABASE_URL=postgresql://user:pass@host:5432/db
FLASK_ENV=production
FLASK_APP=app.py
SECRET_KEY=tu_secret_key
PORT=5000
```

---

## 🚀 **PASO 7: DESPLEGAR Y VERIFICAR**

### **7.1 Desplegar el Stack**

```
1. En Portainer, scroll hasta el final

2. Verifica que:
   ✓ docker-compose.yml está pegado
   ✓ Variables de entorno configuradas
   ✓ No hay errores de sintaxis (rojos en el editor)

3. Click: "Deploy the stack" (botón azul grande)

4. Espera 2-5 minutos mientras:
   🔄 Portainer descarga/construye la imagen
   🔄 Traefik detecta el nuevo servicio
   🔄 SSL se configura automáticamente
```

### **7.2 Verificar Estado**

#### **En Portainer:**
```
1. Ve a: Stacks → mi-proyecto-api

2. Debe mostrar:
   Status: ✅ 1 running (verde)

3. Click en el contenedor para ver detalles

4. Ve a: "Logs"
   - No debe haber errores rojos
   - Debe mostrar logs de inicio de tu app
```

#### **Health Check:**
```
En Portainer → Container → Health

Debería mostrar:
Status: ✅ Healthy

(Espera 30-60 segundos después del inicio)
```

### **7.3 Verificar desde Navegador**

```
Abre: https://api.miproyecto.com/

Deberías ver:
✅ Respuesta de tu API
✅ HTTPS funcionando (candado verde)
✅ Sin errores 502/503
```

**Ejemplos de respuestas esperadas:**
```json
// FastAPI típico:
{
  "message": "API funcionando",
  "status": "running"
}

// Node.js/Express típico:
{
  "status": "ok",
  "version": "1.0.0"
}
```

### **7.4 Verificar SSL**

```
En el navegador:
✓ Candado verde en la barra de direcciones
✓ "Conexión segura" visible
✓ Certificado válido de Let's Encrypt
✓ Sin advertencias de seguridad
```

---

## 🔧 **TROUBLESHOOTING**

### **❌ Error: "Image not found"**

**Causa:** La imagen Docker no existe en el VPS

**Solución:**
```bash
# Desde PuTTY
cd /root/mi-proyecto-api
docker build -t tu-usuario/nombre-proyecto:latest .

# Verificar
docker images | grep tu-usuario
```

---

### **❌ Error: "Network traefik_default not found"**

**Causa:** La red de Traefik no existe

**Solución:**
```bash
# Desde PuTTY
docker network ls | grep traefik

# Deberías ver:
# abc123def456   traefik_default   overlay   swarm

# Si NO existe, créala (raro, pero puede pasar):
docker network create --driver overlay traefik_default

# Verificar que Traefik esté corriendo:
docker service ls | grep traefik

# Si Traefik no está corriendo:
# Portainer → Stacks → traefik → Start
```

---

### **❌ Error: "502 Bad Gateway"**

**Causa:** Traefik no puede conectar con tu contenedor

**Solución:**
```
1. Verifica que el contenedor esté corriendo:
   Portainer → Stacks → mi-proyecto-api → Status

2. Verifica el puerto en docker-compose.yml:
   - traefik.http.services.mi-proyecto.loadbalancer.server.port=8000
   - Debe coincidir con el puerto interno de tu app

3. Verifica logs:
   Portainer → Container → Logs
   Busca errores de inicio

4. Verifica DNS:
   Debe estar propagado: api.miproyecto.com → IP_VPS
```

---

### **❌ Error: "CORS blocked"**

**Causa:** Frontend no puede llamar al backend

**Solución:**
```
1. Verifica ALLOWED_ORIGINS en variables de entorno:
   - Debe ser: https://tudominio.com
   - Sin "/" al final
   - Con https://

2. Verifica labels de CORS en docker-compose.yml:
   - accesscontrolalloworiginlist debe coincidir

3. Actualiza el stack:
   Portainer → Stacks → mi-proyecto-api → Editor
   Verifica y actualiza
   Click: "Update the stack"
```

---

### **❌ Error: "Certificate SSL not working"**

**Causa:** DNS no propagado o Traefik no detectó el dominio

**Solución:**
```
1. Verifica DNS propagado:
   https://dnschecker.org/
   api.miproyecto.com debe apuntar a IP_VPS

2. Verifica label en docker-compose.yml:
   - traefik.http.routers.mi-proyecto.rule=Host(`api.miproyecto.com`)
   - El dominio debe coincidir EXACTAMENTE

3. Reinicia Traefik si es necesario:
   Portainer → Stacks → traefik → Restart

4. Espera 5-10 minutos (Let's Encrypt puede tardar)
```

---

### **❌ Contenedor se detiene inmediatamente**

**Causa:** Error en la aplicación al iniciar

**Solución:**
```
1. Ve a logs:
   Portainer → Container → Logs

2. Busca errores:
   - Variables de entorno faltantes
   - Conexión a base de datos fallida
   - Errores de sintaxis

3. Verifica health check:
   Si tu app no tiene /health, omite el healthcheck o
   cámbialo a otro endpoint

4. Prueba localmente primero:
   docker run --rm -p 8000:8000 --env-file .env tu-imagen
```

---

## 📋 **PLANTILLAS REUTILIZABLES**

### **Dockerfile - FastAPI (Python)**

```dockerfile
FROM python:3.13-slim

WORKDIR /app

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1

# Instalar dependencias del sistema
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    postgresql-client \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copiar requirements
COPY requirements.txt .

# Instalar dependencias Python
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Copiar código
COPY . .

# Crear usuario no-root
RUN useradd -m -u 1000 appuser && \
    chown -R appuser:appuser /app

USER appuser

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

---

### **Dockerfile - Node.js/Express**

```dockerfile
FROM node:20-slim

WORKDIR /app

# Copiar archivos de dependencias
COPY package*.json ./

# Instalar dependencias
RUN npm ci --only=production

# Copiar código
COPY . .

# Crear usuario no-root
RUN useradd -m -u 1000 appuser && \
    chown -R appuser:appuser /app

USER appuser

EXPOSE 3000

CMD ["node", "server.js"]
# O: CMD ["npm", "start"]
```

---

### **Dockerfile - Flask (Python)**

```dockerfile
FROM python:3.13-slim

WORKDIR /app

ENV PYTHONUNBUFFERED=1

RUN apt-get update && apt-get install -y \
    gcc \
    curl \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN useradd -m -u 1000 appuser && \
    chown -R appuser:appuser /app

USER appuser

EXPOSE 5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
```

---

### **docker-compose.yml - Plantilla Minimalista**

```yaml
version: '3.8'

services:
  backend:
    image: tu-usuario/nombre-proyecto:latest
    container_name: mi-proyecto-backend
    restart: unless-stopped
    networks:
      - traefik_default
    environment:
      - ENVIRONMENT=production
      - PORT=8000
    labels:
      - traefik.enable=true
      - traefik.http.routers.mi-proyecto.rule=Host(`api.miproyecto.com`)
      - traefik.http.routers.mi-proyecto.entrypoints=websecure
      - traefik.http.routers.mi-proyecto.tls.certresolver=letsencryptresolver
      - traefik.http.services.mi-proyecto.loadbalancer.server.port=8000

networks:
  traefik_default:
    external: true
```

---

## ✅ **CHECKLIST COMPLETO POR PROYECTO**

```
PREPARACIÓN:
⬜ Directorio creado en VPS: /root/[nombre-proyecto]
⬜ Archivos subidos al VPS
⬜ Dockerfile presente y correcto
⬜ Imagen Docker construida
⬜ Imagen verificada (docker images)

DNS:
⬜ Registro A creado en Hostinger
⬜ DNS propagado (verificado en dnschecker.org)
⬜ Subdominio apunta a IP_VPS

PORTAINER:
⬜ Stack creado con nombre correcto
⬜ docker-compose.yml pegado y personalizado
⬜ Variables de entorno configuradas
⬜ Stack desplegado exitosamente

VERIFICACIÓN:
⬜ Contenedor corriendo (Status: Running)
⬜ Health check: Healthy
⬜ API responde en https://api.miproyecto.com
⬜ SSL funcionando (candado verde)
⬜ Logs sin errores críticos
⬜ Frontend puede conectar (si aplica)
```

---

## 🎯 **EJEMPLO COMPLETO: PROYECTO BLOG API**

### **Configuración del Ejemplo:**

```
Nombre: blog-api
Imagen: samael/blog-api:latest
Dominio: api.miblog.com
Puerto: 8000
Stack: blog-api
```

### **Paso 1 - Directorio:**
```bash
mkdir -p /root/blog-api
cd /root/blog-api
```

### **Paso 2 - Subir archivos:**
```
WinSCP: C:\MiProyecto\backend → /root/blog-api/
```

### **Paso 3 - Build:**
```bash
docker build -t samael/blog-api:latest .
```

### **Paso 4 - DNS:**
```
Hostinger → A → api.miblog → IP_VPS
```

### **Paso 5 - Stack YAML:**
```yaml
services:
  backend:
    image: samael/blog-api:latest
    container_name: blog-api-backend
    labels:
      - traefik.http.routers.blog-api.rule=Host(`api.miblog.com`)
      - traefik.http.services.blog-api.loadbalancer.server.port=8000
```

### **Paso 6 - Variables:**
```
DATABASE_URL=postgresql://...
JWT_SECRET=tu_secret
ENVIRONMENT=production
PORT=8000
```

### **Resultado:**
```
✅ https://api.miblog.com funcionando
✅ SSL automático
✅ Listo para producción
```

---

## 💡 **BEST PRACTICES**

### **Nomenclatura:**
- ✅ Usa minúsculas para todo (directorios, stacks, contenedores)
- ✅ Separa palabras con guiones: `mi-proyecto-api`
- ✅ Sé consistente: mismo nombre en imagen, stack y contenedor

### **Seguridad:**
- ✅ Nunca hardcodees credenciales en Dockerfile
- ✅ Usa siempre variables de entorno
- ✅ Usa usuario no-root en contenedores
- ✅ Limita recursos (CPU/RAM) en producción

### **Performance:**
- ✅ Usa `.dockerignore` para excluir archivos innecesarios
- ✅ Ordena Dockerfile para mejor cache (requirements primero)
- ✅ Usa imágenes base oficiales y específicas (python:3.13-slim, no python:latest)

### **Mantenimiento:**
- ✅ Documenta tus variables de entorno
- ✅ Guarda copia del docker-compose.yml en tu repo
- ✅ Monitorea logs regularmente
- ✅ Haz backups de base de datos

---

## 📞 **COMANDOS ÚTILES DE REFERENCIA**

```bash
# Ver servicios corriendo
docker ps

# Ver logs en tiempo real
docker logs -f nombre-contenedor

# Ver recursos usados
docker stats

# Reiniciar contenedor
docker restart nombre-contenedor

# Entrar al contenedor
docker exec -it nombre-contenedor /bin/bash

# Ver redes
docker network ls

# Limpiar imágenes no usadas
docker image prune -a

# Ver volúmenes
docker volume ls
```

---

## 🎉 **RESUMEN DEL PROCESO**

```
1. Preparar → Crear /root/[proyecto] en VPS
2. Subir → Archivos vía WinSCP/SCP/Git
3. Build → docker build -t [nombre]:latest .
4. DNS → Hostinger → A → api.xxx → IP_VPS
5. Stack → Portainer → Crear stack → Pegar YAML
6. Env → Variables de entorno configuradas
7. Deploy → Click "Deploy the stack"
8. Verify → https://api.xxx.com funcionando
```

---

---

## 🔑 **REFERENCIA RÁPIDA: VALORES EXACTOS DE TU INFRAESTRUCTURA**

### **🐋 PORTAINER:**
```
URL:      https://iagentekportainer.iagentek.com.mx
User:     admin
Pass:     iagentek_123
Env:      primary
```

### **🌐 REDES DOCKER:**
```
Red principal:   traefik_default
Red interna:     iagenteknet (opcional)
Tipo:            External overlay (Docker Swarm)
Comando verificar: docker network ls
```

### **🔒 TRAEFIK:**
```
Stack name:        traefik
Entrypoint HTTPS:  websecure
Cert Resolver:     letsencryptresolver
Verificar:         docker service ls | grep traefik
```

### **🗄️ SUPABASE:**
```
URL:      https://iagenteksupabase.iagentek.com.mx
DB Host:  iagenteksupabase.iagentek.com.mx
Port:     5432
User:     postgres
Pass:     YOUR_DB_PASSWORD
Stack:    supabase
Network:  traefik_default
```

### **📁 ESTRUCTURA VPS:**
```
Base proyectos:  /root/
Ejemplo:         /root/talent-matcher/
                 /root/mi-proyecto-api/
```

### **🏷️ PATRÓN DE NOMBRES:**
```
Imagen:    iagentek/[nombre-proyecto]:latest
Stack:     [nombre-proyecto]
Container: [nombre-proyecto]-backend
Domain:    api.[nombre-proyecto].iagentek.com.mx
Network:   traefik_default (SIEMPRE)
```

### **⚙️ CONFIGURACIÓN TRAEFIK ESTÁNDAR:**
```yaml
labels:
  - traefik.enable=true
  - traefik.http.routers.[nombre].rule=Host(`api.[proyecto].com`)
  - traefik.http.routers.[nombre].entrypoints=websecure
  - traefik.http.routers.[nombre].tls.certresolver=letsencryptresolver
  - traefik.http.services.[nombre].loadbalancer.server.port=8000
```

### **📊 RECURSOS TÍPICOS:**
```
CPU max:    2 cores
RAM max:    2 GB
CPU min:    0.5 cores
RAM min:    512 MB
```

---

**¡Esta guía es completamente replicable para cualquier proyecto!** 🚀

**Desarrollado por Samael Hernández**  
Basado en la experiencia desplegando múltiples proyectos en Portainer + Traefik + VPS

