-- ================================================
-- PASO 2: Crear tablas principales con prefijo TalentMatcher_
-- ================================================
-- Este script crea las tablas para almacenar:
-- - CVs
-- - Vacantes
-- - Matches (resultados de análisis)
-- ================================================

-- Tabla: TalentMatcher_cvs
-- Almacena información de CVs analizados
CREATE TABLE IF NOT EXISTS public.TalentMatcher_cvs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    filename VARCHAR(255),
    file_path TEXT,
    text_content TEXT,
    embedding vector(1536),  -- OpenAI embedding dimension
    skills JSONB,
    experience_years INTEGER,
    education JSONB,
    languages JSONB,
    certifications JSONB,
    summary TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Tabla: TalentMatcher_vacantes
-- Almacena descripciones de puestos
CREATE TABLE IF NOT EXISTS public.TalentMatcher_vacantes (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    title VARCHAR(500),
    description TEXT NOT NULL,
    embedding vector(1536),  -- OpenAI embedding dimension
    required_skills JSONB,
    preferred_skills JSONB,
    experience_required INTEGER,
    education_required JSONB,
    responsibilities JSONB,
    summary TEXT,
    status VARCHAR(50) DEFAULT 'active',
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Tabla: TalentMatcher_matches
-- Almacena resultados de análisis de afinidad
CREATE TABLE IF NOT EXISTS public.TalentMatcher_matches (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    cv_id UUID REFERENCES public.TalentMatcher_cvs(id) ON DELETE SET NULL,
    vacante_id UUID REFERENCES public.TalentMatcher_vacantes(id) ON DELETE SET NULL,
    cv_text TEXT,  -- Texto resumido para matches sin CV guardado
    vacante_text TEXT,  -- Texto resumido para matches sin vacante guardada
    score DECIMAL(5,3) NOT NULL,  -- Score final (0.000 a 1.000)
    cv_embedding vector(1536),
    jd_embedding vector(1536),
    semantic_score DECIMAL(5,3),
    keywords_score DECIMAL(5,3),
    experience_score DECIMAL(5,3),
    recommendations JSONB,
    metadata JSONB,  -- Información adicional
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Índices para mejorar performance
CREATE INDEX IF NOT EXISTS idx_TalentMatcher_cvs_created_at ON public.TalentMatcher_cvs(created_at DESC);
CREATE INDEX IF NOT EXISTS idx_TalentMatcher_vacantes_status ON public.TalentMatcher_vacantes(status);
CREATE INDEX IF NOT EXISTS idx_TalentMatcher_vacantes_created_at ON public.TalentMatcher_vacantes(created_at DESC);
CREATE INDEX IF NOT EXISTS idx_TalentMatcher_matches_score ON public.TalentMatcher_matches(score DESC);
CREATE INDEX IF NOT EXISTS idx_TalentMatcher_matches_created_at ON public.TalentMatcher_matches(created_at DESC);

-- Índices para búsqueda vectorial (pgvector)
-- Usando HNSW (Hierarchical Navigable Small World) para búsquedas eficientes
CREATE INDEX IF NOT EXISTS idx_TalentMatcher_cvs_embedding_hnsw 
    ON public.TalentMatcher_cvs USING hnsw (embedding vector_cosine_ops);

CREATE INDEX IF NOT EXISTS idx_TalentMatcher_vacantes_embedding_hnsw 
    ON public.TalentMatcher_vacantes USING hnsw (embedding vector_cosine_ops);

CREATE INDEX IF NOT EXISTS idx_TalentMatcher_matches_cv_embedding_hnsw 
    ON public.TalentMatcher_matches USING hnsw (cv_embedding vector_cosine_ops);

CREATE INDEX IF NOT EXISTS idx_TalentMatcher_matches_jd_embedding_hnsw 
    ON public.TalentMatcher_matches USING hnsw (jd_embedding vector_cosine_ops);

-- Comentarios para documentación
COMMENT ON TABLE public.TalentMatcher_cvs IS 'Almacena CVs analizados con embeddings para búsqueda semántica';
COMMENT ON TABLE public.TalentMatcher_vacantes IS 'Almacena descripciones de vacantes con embeddings';
COMMENT ON TABLE public.TalentMatcher_matches IS 'Almacena resultados de análisis de afinidad CV-Vacante';

COMMENT ON COLUMN public.TalentMatcher_cvs.embedding IS 'Vector embedding generado por OpenAI (1536 dimensiones)';
COMMENT ON COLUMN public.TalentMatcher_vacantes.embedding IS 'Vector embedding generado por OpenAI (1536 dimensiones)';
COMMENT ON COLUMN public.TalentMatcher_matches.score IS 'Score final de afinidad entre 0.000 y 1.000';

-- Mensaje de confirmación
DO $$
BEGIN
    RAISE NOTICE '✅ Tablas creadas correctamente';
    RAISE NOTICE '✅ Índices creados correctamente';
    RAISE NOTICE '✅ Índices vectoriales HNSW creados para búsquedas eficientes';
END $$;

