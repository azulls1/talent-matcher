# 📋 PREFIJO TalentMatcher_ EN BASE DE DATOS

## ✅ CAMBIOS IMPLEMENTADOS

Todas las tablas, funciones y recursos de base de datos ahora usan el prefijo **`TalentMatcher_`** para evitar conflictos en bases de datos compartidas y facilitar la identificación.

---

## 🗄️ TABLAS

### Antes → Después

| Antiguo | Nuevo |
|---------|-------|
| `public.cvs` | `public.TalentMatcher_cvs` |
| `public.vacantes` | `public.TalentMatcher_vacantes` |
| `public.matches` | `public.TalentMatcher_matches` |

---

## 🔍 FUNCIONES

### Antes → Después

| Antiguo | Nuevo |
|---------|-------|
| `search_similar_cvs()` | `TalentMatcher_search_similar_cvs()` |
| `search_similar_vacantes()` | `TalentMatcher_search_similar_vacantes()` |
| `get_match_statistics()` | `TalentMatcher_get_match_statistics()` |
| `update_updated_at_column()` | `TalentMatcher_update_updated_at_column()` |

---

## 🔔 TRIGGERS

### Antes → Después

| Antiguo | Nuevo |
|---------|-------|
| `trigger_cvs_updated_at` | `trigger_TalentMatcher_cvs_updated_at` |
| `trigger_vacantes_updated_at` | `trigger_TalentMatcher_vacantes_updated_at` |

---

## 📦 STORAGE BUCKET

### Antes → Después

| Antiguo | Nuevo |
|---------|-------|
| `cvs` | `TalentMatcher_cvs` |

**Crear en Supabase Dashboard:**
- **Storage** → **New bucket**
- **Nombre**: `TalentMatcher_cvs`
- **Public**: ❌ NO (privado)

---

## 📑 ÍNDICES

### Índices Generales

- `idx_TalentMatcher_cvs_created_at`
- `idx_TalentMatcher_vacantes_status`
- `idx_TalentMatcher_vacantes_created_at`
- `idx_TalentMatcher_matches_score`
- `idx_TalentMatcher_matches_created_at`

### Índices Vectoriales (HNSW)

- `idx_TalentMatcher_cvs_embedding_hnsw`
- `idx_TalentMatcher_vacantes_embedding_hnsw`
- `idx_TalentMatcher_matches_cv_embedding_hnsw`
- `idx_TalentMatcher_matches_jd_embedding_hnsw`

---

## 📝 ARCHIVOS ACTUALIZADOS

### Scripts SQL

1. ✅ `02_create_tables.sql`
   - Tablas con prefijo TalentMatcher_
   - Índices con prefijo
   - Comentarios actualizados

2. ✅ `03_create_functions.sql`
   - Funciones con prefijo TalentMatcher_
   - Triggers actualizados
   - Referencias a nuevas tablas

3. ✅ `04_setup_storage.sql`
   - Bucket TalentMatcher_cvs
   - Políticas actualizadas

### Documentación

4. ✅ `backend/database/README.md`
   - Ejemplos con nuevos nombres
   - Queries actualizados
   - Comandos de mantenimiento

5. ✅ `CONFIGURACION_FINAL.md`
   - Instrucciones de bucket actualizadas

6. ✅ `EMPEZAR_AQUI.txt`
   - Referencias al bucket actualizado

---

## 🔧 EJEMPLOS DE USO

### Verificar tablas creadas

```sql
SELECT table_name 
FROM information_schema.tables 
WHERE table_schema = 'public' 
AND table_name LIKE 'TalentMatcher_%';
```

### Buscar CVs similares

```sql
SELECT * FROM TalentMatcher_search_similar_cvs(
    ARRAY[0.1, 0.2, ...]::vector(1536),
    0.7,
    10
);
```

### Ver estadísticas

```sql
SELECT * FROM TalentMatcher_get_match_statistics();
```

### Limpiar matches antiguos

```sql
DELETE FROM public.TalentMatcher_matches 
WHERE created_at < NOW() - INTERVAL '90 days';
```

---

## ⚠️ IMPORTANTE

### Si ya ejecutaste los scripts anteriores (sin prefijo):

Tienes dos opciones:

#### Opción 1: Renombrar tablas existentes

```sql
-- Renombrar tablas
ALTER TABLE public.cvs RENAME TO TalentMatcher_cvs;
ALTER TABLE public.vacantes RENAME TO TalentMatcher_vacantes;
ALTER TABLE public.matches RENAME TO TalentMatcher_matches;

-- Renombrar índices (uno por uno)
ALTER INDEX idx_cvs_created_at RENAME TO idx_TalentMatcher_cvs_created_at;
-- ... repetir para todos los índices
```

#### Opción 2: Empezar de cero (Recomendado)

```sql
-- 1. Borrar tablas antiguas
DROP TABLE IF EXISTS public.matches CASCADE;
DROP TABLE IF EXISTS public.cvs CASCADE;
DROP TABLE IF EXISTS public.vacantes CASCADE;

-- 2. Borrar funciones antiguas
DROP FUNCTION IF EXISTS search_similar_cvs CASCADE;
DROP FUNCTION IF EXISTS search_similar_vacantes CASCADE;
DROP FUNCTION IF EXISTS get_match_statistics CASCADE;
DROP FUNCTION IF EXISTS update_updated_at_column CASCADE;

-- 3. Ejecutar los nuevos scripts
-- backend/database/02_create_tables.sql
-- backend/database/03_create_functions.sql
```

---

## ✅ BENEFICIOS DEL PREFIJO

1. **🎯 Identificación clara**: Fácil identificar qué pertenece al proyecto
2. **🔒 Sin conflictos**: No colisiona con otras aplicaciones en la misma BD
3. **📦 Organización**: Todas las tablas agrupadas al listar
4. **🔍 Búsqueda fácil**: Filtrar por prefijo `TalentMatcher_%`
5. **🚀 Escalabilidad**: Múltiples proyectos en la misma instancia

---

## 📋 CHECKLIST DE MIGRACIÓN

Cuando ejecutes los scripts nuevos:

- [ ] Ejecutar `02_create_tables.sql`
- [ ] Verificar que las tablas tengan prefijo `TalentMatcher_`
- [ ] Ejecutar `03_create_functions.sql`
- [ ] Verificar que las funciones tengan prefijo `TalentMatcher_`
- [ ] Crear bucket `TalentMatcher_cvs` en Storage
- [ ] Verificar con queries de prueba

---

## 🎯 RESULTADO

Ahora todos los recursos de base de datos están organizados bajo el prefijo **TalentMatcher_**, facilitando:

- Identificación del proyecto
- Mantenimiento
- Escalabilidad
- Compartir instancias de Supabase

---

**Última actualización**: 2025-10-29  
**Versión**: 2.0 (con prefijos)

