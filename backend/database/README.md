# Scripts de Base de Datos - IAgentek Talent Matcher

## 📋 Orden de Ejecución

Ejecuta los scripts en el siguiente orden en tu instancia de Supabase:

### 1️⃣ Habilitar pgvector
```bash
# Ejecuta: 01_enable_pgvector.sql
```
Este script habilita la extensión **pgvector** necesaria para almacenar y buscar embeddings vectoriales.

### 2️⃣ Crear tablas
```bash
# Ejecuta: 02_create_tables.sql
```
Crea las tablas principales con prefijo **TalentMatcher_**:
- **TalentMatcher_cvs**: Almacena CVs analizados con embeddings
- **TalentMatcher_vacantes**: Almacena descripciones de puestos
- **TalentMatcher_matches**: Almacena resultados de análisis de afinidad

Incluye índices HNSW para búsquedas vectoriales eficientes.

### 3️⃣ Crear funciones y triggers
```bash
# Ejecuta: 03_create_functions.sql
```
Crea funciones útiles con prefijo **TalentMatcher_**:
- `TalentMatcher_search_similar_cvs()`: Busca CVs similares por embedding
- `TalentMatcher_search_similar_vacantes()`: Busca vacantes similares
- `TalentMatcher_get_match_statistics()`: Estadísticas de matches

### 4️⃣ Crear Bucket de Storage
```bash
# Ejecuta: 04_create_storage_bucket.sql
```
Crea el bucket de almacenamiento `TalentMatcher_cvs` automáticamente.

**Configuración:**
- Nombre: `TalentMatcher_cvs`
- Tipo: Privado (no público)
- Límite: 10MB
- Tipos permitidos: PDF

### 5️⃣ Políticas RLS de Storage
```bash
# Ejecuta: 05_storage_rls_policies.sql
```
Configura las políticas de seguridad (RLS) para el bucket `TalentMatcher_cvs`.

**Políticas incluidas:**
- ✅ Lectura pública de CVs
- ✅ Subida/actualización/eliminación por usuarios autenticados
- ✅ Acceso completo para service_role (backend)

**📖 Documentación completa:** `POLITICAS_RLS_STORAGE.md`

### 6️⃣ Agregar Columnas de Información del Candidato
```bash
# Ejecuta: 06_add_candidate_info_columns.sql
```
Agrega columnas adicionales a `TalentMatcher_cvs` para información detallada del candidato.

**Nuevas columnas:**
- 👤 **Información de contacto**: `name`, `email`, `phone`, `location`
- 🔗 **Enlaces profesionales**: `linkedin`, `github`, `portfolio`, `website`
- 📊 **Detalles adicionales**: `experience_details`, `skills_by_category`

⚠️ **IMPORTANTE**: Este script debe ejecutarse **después** de los scripts 01-05.

## 🚀 Cómo Ejecutar

### Opción A: Supabase SQL Editor (Recomendado)

1. Abre tu proyecto en [Supabase Dashboard](https://supabase.com/dashboard)
2. Ve a **SQL Editor**
3. Crea una nueva query
4. Copia y pega el contenido de cada script en orden
5. Ejecuta con el botón **Run** (o Ctrl+Enter)

### Opción B: psql (Línea de comandos)

```bash
# Conectar a tu base de datos
psql "postgresql://postgres:YOUR_DB_PASSWORD@db.iagenteksupabase.iagentek.com.mx:5432/postgres"

# Ejecutar scripts en orden
\i 01_enable_pgvector.sql
\i 02_create_tables.sql
\i 03_create_functions.sql
```

## 📊 Verificar Instalación

```sql
-- Verificar extensión pgvector
SELECT * FROM pg_extension WHERE extname = 'vector';

-- Verificar tablas creadas
SELECT table_name 
FROM information_schema.tables 
WHERE table_schema = 'public' 
AND table_name IN ('TalentMatcher_cvs', 'TalentMatcher_vacantes', 'TalentMatcher_matches');

-- Verificar funciones
SELECT routine_name 
FROM information_schema.routines 
WHERE routine_schema = 'public' 
AND routine_name LIKE 'TalentMatcher_%';

-- Ver estadísticas (inicialmente en cero)
SELECT * FROM TalentMatcher_get_match_statistics();
```

## 🗂️ Estructura de Tablas

### Tabla: TalentMatcher_cvs
- Almacena CVs analizados
- Embedding vectorial (1536 dimensiones)
- Skills, experiencia, educación, idiomas
- Índice HNSW para búsqueda semántica

### Tabla: TalentMatcher_vacantes
- Descripciones de puestos
- Embedding vectorial
- Skills requeridas y preferidas
- Estado (active/inactive)

### Tabla: TalentMatcher_matches
- Resultados de análisis CV ↔ Vacante
- Score final y por método
- Embeddings de ambos documentos
- Recomendaciones en JSON

## 🔍 Búsquedas Vectoriales

Los índices HNSW permiten búsquedas extremadamente rápidas:

```sql
-- Buscar CVs similares a un embedding
SELECT * FROM TalentMatcher_search_similar_cvs(
    ARRAY[0.1, 0.2, ...]::vector(1536),  -- Tu embedding
    0.7,  -- Umbral de similitud (70%)
    10    -- Top 10 resultados
);

-- Buscar vacantes similares
SELECT * FROM TalentMatcher_search_similar_vacantes(
    ARRAY[0.1, 0.2, ...]::vector(1536),
    0.7,
    10
);
```

## ⚠️ Notas Importantes

- **pgvector** debe estar disponible en tu instancia de Supabase (incluido por defecto)
- Los embeddings de OpenAI tienen **1536 dimensiones** (text-embedding-3-small)
- Los índices HNSW mejoran la performance pero ocupan espacio
- El bucket de Storage **"TalentMatcher_cvs"** debe crearse manualmente
- Todas las tablas y funciones usan el prefijo **TalentMatcher_** para evitar conflictos

## 🛠️ Mantenimiento

### Limpiar matches antiguos
```sql
-- Borrar matches de más de 90 días
DELETE FROM public.TalentMatcher_matches 
WHERE created_at < NOW() - INTERVAL '90 days';
```

### Vaciar todas las tablas (⚠️ CUIDADO)
```sql
-- Solo en desarrollo/testing
TRUNCATE TABLE public.TalentMatcher_matches CASCADE;
TRUNCATE TABLE public.TalentMatcher_cvs CASCADE;
TRUNCATE TABLE public.TalentMatcher_vacantes CASCADE;
```

### Re-indexar para optimizar
```sql
-- Reconstruir índices vectoriales
REINDEX INDEX idx_TalentMatcher_cvs_embedding_hnsw;
REINDEX INDEX idx_TalentMatcher_vacantes_embedding_hnsw;
```

## 📞 Soporte

Si encuentras errores al ejecutar los scripts:

1. Verifica que pgvector esté habilitado
2. Confirma que tienes permisos de superuser
3. Revisa los logs de Supabase
4. Consulta la documentación de pgvector: https://github.com/pgvector/pgvector

---

**IAgentek Talent Matcher** - Database Setup

