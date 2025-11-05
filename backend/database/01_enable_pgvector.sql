-- ================================================
-- PASO 1: Habilitar extensión pgvector
-- ================================================
-- Proyecto: IAgentek TalentMatcher
-- Este script debe ejecutarse PRIMERO
-- Habilita pgvector para almacenar y buscar embeddings
-- Requerido para las tablas TalentMatcher_cvs, TalentMatcher_vacantes, TalentMatcher_matches
-- ================================================

-- Crear extensión pgvector (para embeddings/vectores)
CREATE EXTENSION IF NOT EXISTS vector;

-- Verificar que se instaló correctamente
SELECT * FROM pg_extension WHERE extname = 'vector';

-- Mensaje de confirmación
DO $$
BEGIN
    RAISE NOTICE '✅ Extensión pgvector habilitada correctamente';
    RAISE NOTICE '📊 La base de datos está lista para IAgentek TalentMatcher';
    RAISE NOTICE '👉 Siguiente paso: Ejecutar 02_create_tables.sql';
END $$;

