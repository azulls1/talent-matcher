-- ================================================
-- PASO 4: Configurar Storage para CVs con prefijo TalentMatcher_
-- ================================================
-- Este script configura el bucket de almacenamiento
-- para archivos PDF de CVs en Supabase Storage
-- ================================================

-- NOTA: Este script es informativo.
-- El bucket "TalentMatcher_cvs" debe crearse manualmente en Supabase Dashboard:
-- 1. Ve a Storage en Supabase Dashboard
-- 2. Crea un nuevo bucket llamado "TalentMatcher_cvs"
-- 3. Configura las políticas de acceso según necesites

-- Políticas RLS (Row Level Security) para el bucket TalentMatcher_cvs
-- Estas se configuran en Supabase Dashboard > Storage > Policies

-- Política 1: Permitir subida de archivos (INSERT)
-- CREATE POLICY "Allow public uploads"
-- ON storage.objects FOR INSERT
-- TO public
-- WITH CHECK (bucket_id = 'TalentMatcher_cvs');

-- Política 2: Permitir lectura de archivos (SELECT)
-- CREATE POLICY "Allow public downloads"
-- ON storage.objects FOR SELECT
-- TO public
-- USING (bucket_id = 'TalentMatcher_cvs');

-- Política 3: Permitir borrado solo por service_role
-- CREATE POLICY "Allow service_role deletes"
-- ON storage.objects FOR DELETE
-- TO service_role
-- USING (bucket_id = 'TalentMatcher_cvs');

-- Mensaje de información
DO $$
BEGIN
    RAISE NOTICE '📦 CONFIGURACIÓN DE STORAGE';
    RAISE NOTICE '========================================';
    RAISE NOTICE '';
    RAISE NOTICE '⚠️  ACCIÓN MANUAL REQUERIDA:';
    RAISE NOTICE '';
    RAISE NOTICE '1. Ve a Supabase Dashboard';
    RAISE NOTICE '2. Navega a Storage';
    RAISE NOTICE '3. Crea un bucket llamado: TalentMatcher_cvs';
    RAISE NOTICE '4. Configura las políticas de acceso';
    RAISE NOTICE '';
    RAISE NOTICE 'Configuración recomendada:';
    RAISE NOTICE '- Nombre: TalentMatcher_cvs';
    RAISE NOTICE '- Public: false (para mayor seguridad)';
    RAISE NOTICE '- File size limit: 10MB';
    RAISE NOTICE '- Allowed MIME types: application/pdf';
    RAISE NOTICE '';
    RAISE NOTICE '========================================';
END $$;

