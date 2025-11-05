# 🔒 POLÍTICAS RLS PARA STORAGE - TalentMatcher_cvs

## ✅ ¿QUÉ SON LAS POLÍTICAS RLS?

**RLS (Row Level Security)** son políticas de seguridad que controlan:
- ✅ Quién puede **leer** archivos del bucket
- ✅ Quién puede **subir** archivos
- ✅ Quién puede **actualizar** archivos
- ✅ Quién puede **eliminar** archivos

---

## 📋 NUEVO SCRIPT CREADO

Se ha creado el archivo: **`05_storage_rls_policies.sql`**

Este script contiene **5 políticas RLS** para el bucket `TalentMatcher_cvs`.

---

## 🚀 CÓMO USAR

### Opción 1: Ejecución Automática (Recomendada)

**Ejecuta los scripts en este orden:**

```
1. ✅ 01_enable_pgvector.sql       (ya ejecutado)
2. ✅ 02_create_tables.sql         (ya ejecutado)
3. ✅ 03_create_functions.sql      (ya ejecutado)
4. ⚠️  04_setup_storage.sql        (solo informativo - leer)
5. 🆕 05_storage_rls_policies.sql  (NUEVO - ejecutar)
```

**Pasos:**

1. Ve a **Supabase Dashboard** → **Storage**
2. **Crea el bucket manualmente:**
   - Nombre: `TalentMatcher_cvs`
   - Public: ❌ NO (privado)
   
3. Ve a **SQL Editor** → **New query**
4. Copia **TODO** el contenido de `05_storage_rls_policies.sql`
5. Pégalo y ejecuta **(Run)**

**✅ Deberías ver:**
```
✅ Políticas RLS configuradas
📊 Total de políticas creadas: 5
```

---

### Opción 2: Configuración Manual en Dashboard

Si prefieres usar la interfaz de Supabase:

1. Ve a **Storage** → **Policies**
2. Selecciona la tabla `objects`
3. Crea las políticas manualmente usando los ejemplos del script

---

## 📊 POLÍTICAS INCLUIDAS

### 1. **Lectura Pública** 📖
```sql
"Public read access for TalentMatcher CVs"
- Comando: SELECT
- Roles: public
- Permite: Descargar CVs
```

### 2. **Subida Autenticada** ⬆️
```sql
"Authenticated users can upload TalentMatcher CVs"
- Comando: INSERT
- Roles: authenticated
- Permite: Usuarios autenticados pueden subir CVs
```

### 3. **Actualización Autenticada** ✏️
```sql
"Authenticated users can update TalentMatcher CVs"
- Comando: UPDATE
- Roles: authenticated
- Permite: Usuarios autenticados pueden actualizar CVs
```

### 4. **Eliminación Autenticada** 🗑️
```sql
"Authenticated users can delete TalentMatcher CVs"
- Comando: DELETE
- Roles: authenticated
- Permite: Usuarios autenticados pueden eliminar CVs
```

### 5. **Acceso Completo Service Role** 🔑
```sql
"Service role full access to TalentMatcher CVs"
- Comando: ALL
- Roles: service_role
- Permite: Backend con service_role tiene acceso total
```

---

## 🔍 VERIFICAR POLÍTICAS

Después de ejecutar el script, verifica con esta query:

```sql
SELECT
    schemaname,
    tablename,
    policyname,
    permissive,
    roles,
    cmd,
    qual,
    with_check
FROM pg_policies
WHERE tablename = 'objects'
AND schemaname = 'storage'
AND policyname LIKE '%TalentMatcher%';
```

**Deberías ver 5 políticas listadas.**

---

## 🔒 CONFIGURACIÓN RECOMENDADA POR ENTORNO

### 🟢 DESARROLLO

Para desarrollo local, puedes usar políticas más permisivas:

**Descomentar en el script:**
```sql
CREATE POLICY "Allow all operations for TalentMatcher CVs (DEV ONLY)"
ON storage.objects FOR ALL
TO public
USING (bucket_id = 'TalentMatcher_cvs')
WITH CHECK (bucket_id = 'TalentMatcher_cvs');
```

Esto permite acceso total sin autenticación (útil para pruebas).

### 🔴 PRODUCCIÓN

Para producción, **USAR LAS 5 POLÍTICAS PRINCIPALES** (no la de desarrollo):

- ✅ Lectura pública (para compartir CVs)
- ✅ Escritura solo autenticada
- ✅ Service role con acceso completo

---

## ⚠️ IMPORTANTE

### Bucket Privado vs Público

**Bucket Privado (Recomendado):**
- Bucket marcado como "Private" en Supabase
- Acceso controlado por políticas RLS
- Mayor seguridad

**Bucket Público:**
- Bucket marcado como "Public"
- Acceso directo a archivos sin políticas
- ⚠️ Menos seguro

**Para este proyecto: USA BUCKET PRIVADO** con políticas RLS.

---

## 🔧 CÓMO FUNCIONA CON EL BACKEND

El backend usa **`service_role`** (no `anon_key`) para operaciones de storage:

### En `backend/app/core/supabase_client.py`:

```python
supabase = create_client(
    settings.SUPABASE_URL,
    settings.SUPABASE_SERVICE_KEY  # ← Usa service_role
)
```

**Con service_role:**
- ✅ Puede subir archivos
- ✅ Puede leer archivos
- ✅ Puede eliminar archivos
- ✅ Bypassa las políticas de autenticación

---

## 📝 QUERIES ÚTILES

### Ver todas las políticas de storage:
```sql
SELECT policyname, cmd, roles
FROM pg_policies
WHERE tablename = 'objects'
AND schemaname = 'storage';
```

### Ver solo políticas de TalentMatcher:
```sql
SELECT policyname, cmd, roles
FROM pg_policies
WHERE tablename = 'objects'
AND schemaname = 'storage'
AND policyname LIKE '%TalentMatcher%';
```

### Eliminar todas las políticas de TalentMatcher:
```sql
-- ⚠️ CUIDADO - Esto borra todas las políticas
DROP POLICY IF EXISTS "Public read access for TalentMatcher CVs" ON storage.objects;
DROP POLICY IF EXISTS "Authenticated users can upload TalentMatcher CVs" ON storage.objects;
DROP POLICY IF EXISTS "Authenticated users can update TalentMatcher CVs" ON storage.objects;
DROP POLICY IF EXISTS "Authenticated users can delete TalentMatcher CVs" ON storage.objects;
DROP POLICY IF EXISTS "Service role full access to TalentMatcher CVs" ON storage.objects;
```

### Recrear políticas:
```sql
-- Ejecuta nuevamente: 05_storage_rls_policies.sql
```

---

## 🆘 SOLUCIÓN DE PROBLEMAS

### Error: "new row violates row-level security policy"

**Causa:** Las políticas RLS están bloqueando la operación.

**Solución:**
1. Verifica que el bucket se llama exactamente `TalentMatcher_cvs`
2. Verifica que ejecutaste `05_storage_rls_policies.sql`
3. Verifica que el backend usa `SUPABASE_SERVICE_KEY` (no `ANON_KEY`)

### Error: "permission denied for table objects"

**Causa:** RLS no está habilitado o las políticas no existen.

**Solución:**
```sql
-- Habilitar RLS
ALTER TABLE storage.objects ENABLE ROW LEVEL SECURITY;

-- Ejecutar 05_storage_rls_policies.sql nuevamente
```

### Los archivos no se pueden descargar

**Causa:** Falta política de lectura.

**Solución:**
```sql
-- Verificar políticas SELECT
SELECT * FROM pg_policies
WHERE tablename = 'objects'
AND cmd = 'SELECT';

-- Si no existe, ejecutar 05_storage_rls_policies.sql
```

---

## 📋 CHECKLIST

Antes de usar storage:

- [ ] Bucket `TalentMatcher_cvs` creado
- [ ] Bucket configurado como **privado**
- [ ] Script `05_storage_rls_policies.sql` ejecutado
- [ ] 5 políticas RLS verificadas
- [ ] Backend usa `SUPABASE_SERVICE_KEY`
- [ ] Prueba de subida funciona
- [ ] Prueba de descarga funciona

---

## 🎯 SIGUIENTE PASO

**Actualizar la documentación principal:**
- `GUIA_DEFINITIVA_PASO_A_PASO.md`
- `backend/database/README.md`

Para incluir el nuevo Paso 5: **Políticas RLS de Storage**

---

**Última actualización:** 2025-10-29  
**Versión:** 2.0 (Con prefijos TalentMatcher_)  
**Archivo:** `backend/database/05_storage_rls_policies.sql`

