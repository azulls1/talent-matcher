-- ================================================
-- PASO 4: Crear Bucket de Storage TalentMatcher_cvs
-- ================================================
-- Proyecto: IAgentek TalentMatcher
-- Este script crea el bucket de almacenamiento automáticamente
-- ================================================

-- Crear el bucket TalentMatcher_cvs
INSERT INTO storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
VALUES (
    'TalentMatcher_cvs',           -- ID del bucket
    'TalentMatcher_cvs',           -- Nombre del bucket
    false,                          -- Public: false (privado)
    10485760,                       -- 10MB en bytes (10 * 1024 * 1024)
    ARRAY['application/pdf']::text[] -- Solo archivos PDF
)
ON CONFLICT (id) DO NOTHING;      -- Si ya existe, no hacer nada

-- Verificar que el bucket se creó
DO $$
DECLARE
    bucket_exists BOOLEAN;
BEGIN
    SELECT EXISTS (
        SELECT 1 FROM storage.buckets WHERE id = 'TalentMatcher_cvs'
    ) INTO bucket_exists;
    
    IF bucket_exists THEN
        RAISE NOTICE '========================================';
        RAISE NOTICE '✅ Bucket creado correctamente';
        RAISE NOTICE '========================================';
        RAISE NOTICE '';
        RAISE NOTICE '📦 Bucket: TalentMatcher_cvs';
        RAISE NOTICE '🔒 Tipo: Privado';
        RAISE NOTICE '📏 Límite de tamaño: 10MB';
        RAISE NOTICE '📄 Tipos permitidos: PDF';
        RAISE NOTICE '';
        RAISE NOTICE '👉 Siguiente paso: Ejecutar 05_storage_rls_policies.sql';
        RAISE NOTICE '';
        RAISE NOTICE '========================================';
    ELSE
        RAISE NOTICE '⚠️  Error: No se pudo crear el bucket';
    END IF;
END $$;

-- Query para ver el bucket creado
SELECT 
    id,
    name,
    public,
    file_size_limit,
    allowed_mime_types,
    created_at
FROM storage.buckets
WHERE id = 'TalentMatcher_cvs';


