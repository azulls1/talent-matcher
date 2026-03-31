# 🚀 DESPLEGAR BACKEND - GUÍA PuTTY + PORTAINER

## 📋 **PASOS COMPLETOS EN ORDEN**

---

## 🔧 **PARTE 1: DESDE PuTTY (SSH)**

### **PASO 1: Conectar a tu VPS con PuTTY**

1. **Abre PuTTY**
2. **Ingresa:**
   - Host Name: `IP-de-tu-VPS`
   - Port: `22`
3. **Click en "Open"**
4. **Login:**
   - Usuario: `root`
   - Contraseña: (tu contraseña)

---

### **PASO 2: Crear el directorio del proyecto**

```bash
# Crear directorio principal
mkdir -p /root/iagentek-talent-matcher

# Entrar al directorio
cd /root/iagentek-talent-matcher

# Verificar que estás en el lugar correcto
pwd
# Deberías ver: /root/iagentek-talent-matcher
```

---

### **PASO 3: Subir el código del backend al VPS**

**Opción A: Usando WinSCP (Recomendado - Más fácil)**

1. **Descarga WinSCP:** https://winscp.net/
2. **Conecta:**
   - Host: IP de tu VPS
   - Usuario: `root`
   - Contraseña: tu contraseña
   - Puerto: `22`
3. **Navega en el servidor a:** `/root/iagentek-talent-matcher/`
4. **Arrastra la carpeta `backend/` desde tu PC:**
   ```
   Desde: C:\Users\azull\OneDrive\Desktop\IAGENTEK TALENT MATCHER\backend
   Hacia: /root/iagentek-talent-matcher/backend/
   ```

**Opción B: Usando SCP desde PowerShell en tu PC**

```powershell
# Desde PowerShell en tu PC (NO en PuTTY)
scp -r "C:\Users\azull\OneDrive\Desktop\IAGENTEK TALENT MATCHER\backend" root@IP-DE-TU-VPS:/root/iagentek-talent-matcher/
```

**Opción C: Clonar desde Git (si tienes el repo en GitHub)**

```bash
# Desde PuTTY
cd /root/iagentek-talent-matcher
git clone https://github.com/tu-usuario/iagentek-talent-matcher.git .
```

---

### **PASO 4: Verificar que el código está en el VPS**

```bash
# Desde PuTTY
cd /root/iagentek-talent-matcher

# Listar archivos
ls -la

# Deberías ver:
# backend/

# Verificar contenido de backend
ls -la backend/

# Deberías ver:
# Dockerfile
# requirements.txt
# app/
# database/
```

---

### **PASO 5: Construir la imagen Docker**

```bash
# Asegúrate de estar en el directorio correcto
cd /root/iagentek-talent-matcher

# Construir la imagen (esto tomará 3-5 minutos)
docker build -t iagentek/talent-matcher-backend:latest ./backend

# Espera a que termine...
# Verás mensajes como:
# Step 1/12 : FROM python:3.13-slim
# Step 2/12 : WORKDIR /app
# ...
# Successfully built abc123def456
# Successfully tagged iagentek/talent-matcher-backend:latest
```

**💡 Si aparecen errores:**
- Lee el mensaje de error
- Copia el error completo
- Me lo pasas y te ayudo

---

### **PASO 6: Verificar que la imagen se creó correctamente**

```bash
# Ver las imágenes Docker
docker images | grep iagentek

# Deberías ver algo como:
# iagentek/talent-matcher-backend   latest   abc123def456   2 minutes ago   500MB

# Si NO aparece, hubo un error en el build
# En ese caso, muéstrame el error
```

---

### **PASO 7: Verificar que la red `iagenteknet` existe**

```bash
# Ver redes Docker
docker network ls | grep iagenteknet

# Deberías ver:
# abc123def456   iagenteknet   overlay   swarm

# Si NO existe (poco probable), créala:
docker network create --driver overlay iagenteknet
```

---

### **PASO 8: (Opcional) Probar la imagen localmente**

```bash
# Prueba rápida de que la imagen funciona
docker run --rm \
  -e SUPABASE_URL=https://iagenteksupabase.iagentek.com.mx \
  -e SUPABASE_ANON_KEY=YOUR_SUPABASE_KEY_HERE \
  -e DATABASE_URL=postgresql://postgres:YOUR_DB_PASSWORD@iagenteksupabase.iagentek.com.mx:5432/postgres \
  -e OPENAI_API_KEY=sk-proj-YOUR_OPENAI_API_KEY_HERE \
  -e ENVIRONMENT=production \
  -p 8888:8000 \
  iagentek/talent-matcher-backend:latest

# Si ves "Uvicorn running on http://0.0.0.0:8000", funciona correctamente
# Presiona Ctrl+C para detener

# NOTA: Este paso es opcional, solo para verificar
```

---

## ✅ **PARTE 1 COMPLETADA**

Si llegaste hasta aquí sin errores:
- ✅ Código del backend está en el VPS
- ✅ Imagen Docker construida: `iagentek/talent-matcher-backend:latest`
- ✅ Red `iagenteknet` existe

**Ahora podemos continuar con Portainer** 🚀

---

## 🐳 **PARTE 2: DESDE PORTAINER**

### **PASO 9: Abrir Portainer**

1. **Abre tu navegador**
2. **Ve a tu Portainer:**
   ```
   https://portainer.iagentek.com.mx
   ```
   (o la URL que uses para Portainer)

3. **Inicia sesión**

---

### **PASO 10: Crear el stack nuevo**

1. **En el menú lateral izquierdo:**
   - Click en **"Stacks"**

2. **Click en el botón:**
   - **"Add stack"** (botón verde en la parte superior)

---

### **PASO 11: Configurar el stack**

1. **Name:**
   ```
   talent-matcher
   ```

2. **Build method:**
   - Selecciona **"Web editor"**

3. **Web editor - Pega este contenido:**

```yaml
version: "3.7"

services:

## --------------------------- IAGENTEK TALENT MATCHER --------------------------- ##

  backend:
    image: iagentek/talent-matcher-backend:latest ## Backend API de Talent Matcher
    
    networks:
      - iagenteknet ## Nome da rede interna
    
    environment:
    ## 🔐 Supabase Configuration
      - SUPABASE_URL=https://iagenteksupabase.iagentek.com.mx
      - SUPABASE_ANON_KEY=YOUR_SUPABASE_KEY_HERE
      - SUPABASE_SERVICE_KEY=YOUR_SUPABASE_KEY_HERE
      - DATABASE_URL=postgresql://postgres:YOUR_DB_PASSWORD@iagenteksupabase.iagentek.com.mx:5432/postgres
      - STORAGE_BUCKET_NAME=TalentMatcher_cvs
    
    ## 🤖 OpenAI Configuration
      - OPENAI_API_KEY=sk-proj-YOUR_OPENAI_API_KEY_HERE
    
    ## ⚙️ Application Configuration
      - ENVIRONMENT=production
      - PORT=8100
      - ALLOWED_ORIGINS=https://talentmatcher.iagentek.com.mx
      - MAX_FILE_SIZE_MB=10
    
    deploy:
      mode: replicated
      replicas: 1
      placement:
        constraints:
          - node.role == manager
      resources:
        limits:
          cpus: "2"
          memory: 2048M
        reservations:
          cpus: "0.5"
          memory: 512M
      labels:
        - traefik.enable=true
        - traefik.http.routers.iagentek-backend.rule=Host(`api.talentmatcher.iagentek.com.mx`)
        - traefik.http.routers.iagentek-backend.entrypoints=websecure
        - traefik.http.routers.iagentek-backend.priority=1
        - traefik.http.routers.iagentek-backend.tls.certresolver=letsencryptresolver
        - traefik.http.routers.iagentek-backend.service=iagentek-backend
        - traefik.http.services.iagentek-backend.loadbalancer.server.port=8100
        - traefik.http.services.iagentek-backend.loadbalancer.passHostHeader=true
        - traefik.http.middlewares.iagentek-cors.headers.accesscontrolallowmethods=GET,POST,PUT,DELETE,OPTIONS
        - traefik.http.middlewares.iagentek-cors.headers.accesscontrolalloworiginlist=https://talentmatcher.iagentek.com.mx
        - traefik.http.middlewares.iagentek-cors.headers.accesscontrolmaxage=100
        - traefik.http.middlewares.iagentek-cors.headers.addvaryheader=true
        - traefik.http.routers.iagentek-backend.middlewares=iagentek-cors@docker

## --------------------------- IAGENTEK TALENT MATCHER --------------------------- ##

networks:
  iagenteknet:
    external: true
    name: iagenteknet
```

---

### **PASO 12: Desplegar el stack**

1. **Scroll down hasta el final del editor**

2. **Click en el botón verde:**
   ```
   "Deploy the stack"
   ```

3. **Espera 30-60 segundos**
   - Verás un mensaje de "Deployment in progress..."
   - Luego verás "Stack successfully deployed"

---

### **PASO 13: Verificar que el servicio está corriendo**

1. **En Portainer, ve a:**
   - **Stacks** → **talent-matcher**

2. **Deberías ver:**
   - Estado: **running** (verde)
   - Container: `talent-matcher_backend`

3. **Click en el container `talent-matcher_backend`**

4. **Click en "Logs"**

5. **Deberías ver algo como:**
   ```
   INFO:     Started server process [1]
   INFO:     Waiting for application startup.
   INFO:     Application startup complete.
   INFO:     Uvicorn running on http://0.0.0.0:8000
   ```

---

## ✅ **VERIFICACIÓN FINAL**

### **Prueba 1: Desde el navegador**

```
https://api.talentmatcher.iagentek.com.mx
```

**Deberías ver:**
```json
{
  "message": "IAgentek Talent Matcher API",
  "status": "running"
}
```

### **Prueba 2: Documentación de la API**

```
https://api.talentmatcher.iagentek.com.mx/docs
```

**Deberías ver:**
La interfaz de Swagger UI con todos los endpoints

### **Prueba 3: Desde el frontend**

```
https://talentmatcher.iagentek.com.mx
```

**Intenta:**
- Subir un CV
- Crear una vacante
- Ver el matching

---

## 🆘 **SOLUCIÓN DE PROBLEMAS**

### Error: "image not found" en Portainer

**Vuelve a PuTTY:**
```bash
# Verifica que la imagen existe
docker images | grep iagentek

# Si no aparece, reconstruye:
cd /root/iagentek-talent-matcher
docker build -t iagentek/talent-matcher-backend:latest ./backend
```

### Error: "network not found"

**Desde PuTTY:**
```bash
# Verifica la red
docker network ls | grep iagenteknet

# Si no existe, créala:
docker network create --driver overlay iagenteknet
```

### El servicio no inicia

**Desde PuTTY:**
```bash
# Ver logs del servicio
docker service logs talent-matcher_backend

# Ver estado del servicio
docker service ps talent-matcher_backend

# Reiniciar el servicio
docker service update --force talent-matcher_backend
```

### Error de conexión a Supabase

**Desde PuTTY:**
```bash
# Verificar que Supabase está corriendo
docker service ls | grep supabase

# Probar conectividad
curl https://iagenteksupabase.iagentek.com.mx

# Debería devolver HTML de Supabase
```

### Error 502 Bad Gateway

- **Espera 1-2 minutos:** La aplicación está iniciando
- **Verifica los logs en Portainer**
- **Verifica que Traefik esté corriendo:**
  ```bash
  docker service ls | grep traefik
  ```

---

## 📋 **CHECKLIST COMPLETO**

### Desde PuTTY (Parte 1):
- [ ] Conectado a VPS con PuTTY
- [ ] Directorio creado: `/root/iagentek-talent-matcher/`
- [ ] Código subido: `/root/iagentek-talent-matcher/backend/`
- [ ] Imagen construida: `docker images | grep iagentek` muestra la imagen
- [ ] Red verificada: `docker network ls | grep iagenteknet`

### Desde Portainer (Parte 2):
- [ ] Portainer abierto y con sesión iniciada
- [ ] Stack nuevo creado: nombre `talent-matcher`
- [ ] YAML pegado correctamente
- [ ] Stack desplegado exitosamente
- [ ] Logs muestran "Uvicorn running"

### Verificación (Navegador):
- [ ] API responde: `https://api.talentmatcher.iagentek.com.mx`
- [ ] Docs funcionan: `/docs`
- [ ] SSL funcionando: HTTPS sin advertencias
- [ ] Frontend conecta: puede subir CVs

---

## 🎯 **PRÓXIMOS PASOS DESPUÉS DEL DEPLOY**

1. **Monitorear logs en Portainer** (primeras 24 horas)
2. **Probar todas las funcionalidades** del frontend
3. **Verificar que los archivos se suben correctamente** a Supabase Storage
4. **Configurar backups** de la base de datos (si no están configurados)
5. **Monitoreo de recursos** (CPU, RAM) en Portainer

---

## 💡 **COMANDOS ÚTILES PARA PuTTY**

```bash
# Ver todos los servicios
docker service ls

# Ver logs en tiempo real
docker service logs -f talent-matcher_backend

# Ver estado detallado del servicio
docker service ps talent-matcher_backend

# Reiniciar el servicio
docker service update --force talent-matcher_backend

# Ver uso de recursos
docker stats

# Ver todas las redes
docker network ls

# Ver detalles de la red
docker network inspect iagenteknet
```

---

¡LISTO! 🎉

Sigue estos pasos en orden y tu backend estará desplegado en producción.

