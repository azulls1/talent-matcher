# 🚀 CONSTRUIR Y DESPLEGAR BACKEND - PORTAINER

## ⚠️ IMPORTANTE: NECESITAS CONSTRUIR LA IMAGEN PRIMERO

Como usas Docker Swarm (igual que tu N8N), **NO puedes hacer `build` directamente en el stack**. 

Primero necesitas **construir la imagen Docker**, y luego desplegarla.

---

## 📦 PASO 1: SUBIR EL CÓDIGO AL VPS

### Opción A: Usando FileZilla/WinSCP

1. **Conecta a tu VPS:**
   - Host: `tu-vps-ip`
   - Usuario: `root`
   - Contraseña: tu contraseña
   - Puerto: `22`

2. **Crea el directorio:**
   ```
   /root/iagentek-talent-matcher
   ```

3. **Sube SOLO la carpeta `backend/`:**
   ```
   /root/iagentek-talent-matcher/backend/
   ```

### Opción B: Usando SSH y Git (más rápido)

```bash
# Conéctate por SSH
ssh root@tu-vps

# Ve al directorio root
cd /root

# Clona el repositorio (si lo tienes en Git)
git clone https://github.com/tu-usuario/iagentek-talent-matcher.git

# O sube manualmente con SCP desde tu PC
# scp -r "C:\Users\azull\OneDrive\Desktop\IAGENTEK TALENT MATCHER\backend" root@tu-vps:/root/iagentek-talent-matcher/
```

---

## 🔨 PASO 2: CONSTRUIR LA IMAGEN DOCKER

Una vez que el código esté en tu VPS:

```bash
# Conéctate por SSH
ssh root@tu-vps

# Ve al directorio del proyecto
cd /root/iagentek-talent-matcher

# Construye la imagen Docker
docker build -t iagentek/talent-matcher-backend:latest ./backend

# Verifica que se creó correctamente
docker images | grep iagentek
```

**Deberías ver algo como:**
```
iagentek/talent-matcher-backend   latest    abc123def456   2 minutes ago   500MB
```

---

## 🐳 PASO 3: DESPLEGAR EN PORTAINER

### 1. Abre Portainer
```
https://tu-portainer-url.com
```

### 2. Ve a Stacks
- **Stacks** → **Add stack**

### 3. Configura el Stack

**Name:**
```
talent-matcher
```

### 4. Pega el Docker Compose

**Web editor:**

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
      - PORT=8000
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
        - traefik.http.services.iagentek-backend.loadbalancer.server.port=8000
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

### 5. Desplegar

- **Scroll down** hasta el final
- Click en **Deploy the stack**

---

## ✅ PASO 4: VERIFICAR QUE FUNCIONA

### 1. Ver los logs en Portainer

- **Stacks** → **talent-matcher** → **backend** → **Logs**

**Deberías ver:**
```
INFO:     Started server process [1]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### 2. Prueba la API desde tu navegador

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

### 3. Prueba desde el frontend

Abre tu aplicación:
```
https://talentmatcher.iagentek.com.mx
```

Y prueba subir un CV para ver si se conecta correctamente.

---

## 🔥 COMANDOS ÚTILES

### Ver logs en tiempo real (SSH)
```bash
docker service logs -f talent-matcher_backend
```

### Ver servicios corriendo
```bash
docker service ls
```

### Reiniciar el servicio
```bash
docker service update --force talent-matcher_backend
```

### Ver detalles del servicio
```bash
docker service inspect talent-matcher_backend
```

---

## 🆘 TROUBLESHOOTING

### Error: "image not found"
```bash
# Verifica que la imagen existe
docker images | grep iagentek

# Si no existe, construye nuevamente
cd /root/iagentek-talent-matcher
docker build -t iagentek/talent-matcher-backend:latest ./backend
```

### Error: "network not found"
```bash
# Verifica que la red existe
docker network ls | grep iagenteknet

# Si no existe, créala
docker network create --driver overlay iagenteknet
```

### El servicio no inicia
```bash
# Ver logs del servicio
docker service logs talent-matcher_backend

# Ver eventos del servicio
docker service ps talent-matcher_backend
```

### Error de conexión a Supabase
- Verifica que el dominio `iagenteksupabase.iagentek.com.mx` resuelve correctamente
- Verifica que las credenciales son correctas
- Prueba la conexión desde el VPS:
```bash
curl https://iagenteksupabase.iagentek.com.mx
```

---

## 📋 CHECKLIST FINAL

- [ ] Código del backend subido al VPS en `/root/iagentek-talent-matcher/backend/`
- [ ] Imagen Docker construida: `iagentek/talent-matcher-backend:latest`
- [ ] Stack creado en Portainer: `talent-matcher`
- [ ] Servicio corriendo sin errores en los logs
- [ ] API responde en `https://api.talentmatcher.iagentek.com.mx`
- [ ] Frontend se conecta correctamente al backend
- [ ] Certificado SSL funcionando (HTTPS)
- [ ] DNS apunta correctamente: `api.talentmatcher.iagentek.com.mx` → IP del VPS

---

## 🎯 PRÓXIMOS PASOS

Una vez que todo funcione:

1. **Configurar backups automáticos** de la base de datos
2. **Monitoreo** con Grafana/Prometheus
3. **CI/CD** para deployments automáticos
4. **Escalar** si es necesario (más réplicas)

---

## 💡 NOTAS IMPORTANTES

1. **Las credenciales están hardcodeadas** en el YAML (igual que tu N8N). Para más seguridad, podrías usar Docker Secrets o variables de entorno de Portainer.

2. **La imagen se construye una sola vez**. Si haces cambios en el código:
   ```bash
   # Reconstruir la imagen
   docker build -t iagentek/talent-matcher-backend:latest ./backend
   
   # Actualizar el servicio en Portainer
   docker service update --force talent-matcher_backend
   ```

3. **El DNS debe apuntar** a tu VPS:
   ```
   Tipo: A
   Nombre: api.talentmatcher
   Valor: IP-de-tu-VPS
   ```

---

¡LISTO! 🎉

