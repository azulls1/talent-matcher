-- ================================================
-- PASO 3: Crear funciones útiles con prefijo TalentMatcher_
-- ================================================
-- Funciones para búsqueda semántica y análisis
-- ================================================

-- Función: Buscar CVs similares a un embedding
CREATE OR REPLACE FUNCTION TalentMatcher_search_similar_cvs(
    query_embedding vector(1536),
    match_threshold float DEFAULT 0.7,
    match_count int DEFAULT 10
)
RETURNS TABLE (
    id UUID,
    filename VARCHAR,
    similarity float,
    summary TEXT,
    skills JSONB,
    created_at TIMESTAMPTZ
)
LANGUAGE plpgsql
AS $$
BEGIN
    RETURN QUERY
    SELECT
        cvs.id,
        cvs.filename,
        1 - (cvs.embedding <=> query_embedding) AS similarity,
        cvs.summary,
        cvs.skills,
        cvs.created_at
    FROM public.TalentMatcher_cvs cvs
    WHERE 1 - (cvs.embedding <=> query_embedding) > match_threshold
    ORDER BY cvs.embedding <=> query_embedding
    LIMIT match_count;
END;
$$;

-- Función: Buscar vacantes similares a un embedding
CREATE OR REPLACE FUNCTION TalentMatcher_search_similar_vacantes(
    query_embedding vector(1536),
    match_threshold float DEFAULT 0.7,
    match_count int DEFAULT 10
)
RETURNS TABLE (
    id UUID,
    title VARCHAR,
    similarity float,
    summary TEXT,
    required_skills JSONB,
    status VARCHAR,
    created_at TIMESTAMPTZ
)
LANGUAGE plpgsql
AS $$
BEGIN
    RETURN QUERY
    SELECT
        v.id,
        v.title,
        1 - (v.embedding <=> query_embedding) AS similarity,
        v.summary,
        v.required_skills,
        v.status,
        v.created_at
    FROM public.TalentMatcher_vacantes v
    WHERE v.status = 'active'
        AND 1 - (v.embedding <=> query_embedding) > match_threshold
    ORDER BY v.embedding <=> query_embedding
    LIMIT match_count;
END;
$$;

-- Función: Obtener estadísticas de matches
CREATE OR REPLACE FUNCTION TalentMatcher_get_match_statistics()
RETURNS TABLE (
    total_matches BIGINT,
    avg_score DECIMAL,
    max_score DECIMAL,
    min_score DECIMAL,
    matches_today BIGINT,
    matches_this_week BIGINT,
    matches_this_month BIGINT
)
LANGUAGE plpgsql
AS $$
BEGIN
    RETURN QUERY
    SELECT
        COUNT(*) AS total_matches,
        AVG(score) AS avg_score,
        MAX(score) AS max_score,
        MIN(score) AS min_score,
        COUNT(*) FILTER (WHERE created_at >= CURRENT_DATE) AS matches_today,
        COUNT(*) FILTER (WHERE created_at >= CURRENT_DATE - INTERVAL '7 days') AS matches_this_week,
        COUNT(*) FILTER (WHERE created_at >= CURRENT_DATE - INTERVAL '30 days') AS matches_this_month
    FROM public.TalentMatcher_matches;
END;
$$;

-- Función: Actualizar timestamp de updated_at automáticamente
CREATE OR REPLACE FUNCTION TalentMatcher_update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

-- Trigger: Actualizar updated_at en cvs
CREATE TRIGGER trigger_TalentMatcher_cvs_updated_at
    BEFORE UPDATE ON public.TalentMatcher_cvs
    FOR EACH ROW
    EXECUTE FUNCTION TalentMatcher_update_updated_at_column();

-- Trigger: Actualizar updated_at en vacantes
CREATE TRIGGER trigger_TalentMatcher_vacantes_updated_at
    BEFORE UPDATE ON public.TalentMatcher_vacantes
    FOR EACH ROW
    EXECUTE FUNCTION TalentMatcher_update_updated_at_column();

-- Mensaje de confirmación
DO $$
BEGIN
    RAISE NOTICE '✅ Funciones creadas correctamente';
    RAISE NOTICE '✅ Triggers creados correctamente';
    RAISE NOTICE '📊 Funciones disponibles:';
    RAISE NOTICE '   - TalentMatcher_search_similar_cvs()';
    RAISE NOTICE '   - TalentMatcher_search_similar_vacantes()';
    RAISE NOTICE '   - TalentMatcher_get_match_statistics()';
END $$;

