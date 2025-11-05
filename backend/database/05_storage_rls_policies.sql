-- ================================================
-- PASO 5: Políticas RLS para Storage TalentMatcher_cvs
-- ================================================
-- Proyecto: IAgentek TalentMatcher
-- Este script configura las políticas de seguridad (RLS)
-- para el bucket TalentMatcher_cvs
-- ================================================
-- EJECUTAR DESPUÉS de crear el bucket manualmente
-- ================================================

-- 1. Habilitar RLS en storage.objects (si no está habilitado)
ALTER TABLE storage.objects ENABLE ROW LEVEL SECURITY;

-- ================================================
-- POLÍTICAS PARA EL BUCKET TalentMatcher_cvs
-- ================================================

-- 2. Política: Permitir lectura pública de CVs
-- Permite que cualquiera pueda descargar los CVs
CREATE POLICY "Public read access for TalentMatcher CVs"
ON storage.objects FOR SELECT
TO public
USING (bucket_id = 'TalentMatcher_cvs');

-- 3. Política: Permitir subida de CVs (usuarios autenticados)
-- Solo usuarios autenticados pueden subir CVs
CREATE POLICY "Authenticated users can upload TalentMatcher CVs"
ON storage.objects FOR INSERT
TO authenticated
WITH CHECK (
    bucket_id = 'TalentMatcher_cvs' 
    AND auth.role() = 'authenticated'
);

-- 4. Política: Permitir actualización de CVs (usuarios autenticados)
-- Solo usuarios autenticados pueden actualizar CVs
CREATE POLICY "Authenticated users can update TalentMatcher CVs"
ON storage.objects FOR UPDATE
TO authenticated
USING (
    bucket_id = 'TalentMatcher_cvs' 
    AND auth.role() = 'authenticated'
);

-- 5. Política: Permitir eliminación de CVs (usuarios autenticados)
-- Solo usuarios autenticados pueden eliminar CVs
CREATE POLICY "Authenticated users can delete TalentMatcher CVs"
ON storage.objects FOR DELETE
TO authenticated
USING (
    bucket_id = 'TalentMatcher_cvs' 
    AND auth.role() = 'authenticated'
);

-- ================================================
-- POLÍTICA ALTERNATIVA (SOLO PARA DESARROLLO)
-- ================================================
-- ⚠️ COMENTAR/DESCOMENTAR SEGÚN NECESITES
-- Esta política es MÁS PERMISIVA y útil para desarrollo
-- En producción, usa las políticas específicas de arriba

-- CREATE POLICY "Allow all operations for TalentMatcher CVs (DEV ONLY)"
-- ON storage.objects FOR ALL
-- TO public
-- USING (bucket_id = 'TalentMatcher_cvs')
-- WITH CHECK (bucket_id = 'TalentMatcher_cvs');

-- ================================================
-- POLÍTICA PARA SERVICE_ROLE (Backend)
-- ================================================
-- Permite que el backend (usando service_role) tenga acceso completo

CREATE POLICY "Service role full access to TalentMatcher CVs"
ON storage.objects FOR ALL
TO service_role
USING (bucket_id = 'TalentMatcher_cvs')
WITH CHECK (bucket_id = 'TalentMatcher_cvs');

-- ================================================
-- VERIFICAR POLÍTICAS CREADAS
-- ================================================

-- Query para verificar que las políticas se aplicaron correctamente
DO $$
DECLARE
    policy_count INTEGER;
BEGIN
    SELECT COUNT(*) INTO policy_count
    FROM pg_policies
    WHERE tablename = 'objects'
    AND schemaname = 'storage'
    AND policyname LIKE '%TalentMatcher%';
    
    RAISE NOTICE '========================================';
    RAISE NOTICE '✅ Políticas RLS configuradas';
    RAISE NOTICE '========================================';
    RAISE NOTICE '';
    RAISE NOTICE '📊 Total de políticas creadas: %', policy_count;
    RAISE NOTICE '';
    RAISE NOTICE '👉 Ejecuta esta query para ver detalles:';
    RAISE NOTICE '';
    RAISE NOTICE 'SELECT policyname, cmd, roles';
    RAISE NOTICE 'FROM pg_policies';
    RAISE NOTICE 'WHERE tablename = ''objects''';
    RAISE NOTICE 'AND schemaname = ''storage''';
    RAISE NOTICE 'AND policyname LIKE ''%%TalentMatcher%%'';';
    RAISE NOTICE '';
    RAISE NOTICE '========================================';
END $$;


