-- ================================================
-- PASO 6: Agregar columnas para información detallada del candidato
-- ================================================
-- Este script agrega campos para almacenar información
-- de contacto, links y detalles adicionales del CV
-- ================================================

-- 1. Agregar columnas de información de contacto a talentmatcher_cvs
ALTER TABLE public.talentmatcher_cvs 
ADD COLUMN IF NOT EXISTS name VARCHAR(255),
ADD COLUMN IF NOT EXISTS email VARCHAR(255),
ADD COLUMN IF NOT EXISTS phone VARCHAR(50),
ADD COLUMN IF NOT EXISTS location VARCHAR(255);

-- 2. Agregar columnas de enlaces profesionales
ALTER TABLE public.talentmatcher_cvs 
ADD COLUMN IF NOT EXISTS linkedin TEXT,
ADD COLUMN IF NOT EXISTS github TEXT,
ADD COLUMN IF NOT EXISTS portfolio TEXT,
ADD COLUMN IF NOT EXISTS website TEXT;

-- 3. Agregar columnas para detalles adicionales (JSONB)
ALTER TABLE public.talentmatcher_cvs 
ADD COLUMN IF NOT EXISTS experience_details JSONB,
ADD COLUMN IF NOT EXISTS skills_by_category JSONB;

-- 4. Agregar índices para búsquedas comunes
CREATE INDEX IF NOT EXISTS idx_talentmatcher_cvs_email 
    ON public.talentmatcher_cvs(email);

CREATE INDEX IF NOT EXISTS idx_talentmatcher_cvs_name 
    ON public.talentmatcher_cvs(name);

-- 5. Comentarios para documentación
COMMENT ON COLUMN public.talentmatcher_cvs.name IS 'Nombre completo del candidato';
COMMENT ON COLUMN public.talentmatcher_cvs.email IS 'Email de contacto del candidato';
COMMENT ON COLUMN public.talentmatcher_cvs.phone IS 'Teléfono del candidato';
COMMENT ON COLUMN public.talentmatcher_cvs.location IS 'Ubicación/ciudad del candidato';
COMMENT ON COLUMN public.talentmatcher_cvs.linkedin IS 'URL del perfil de LinkedIn';
COMMENT ON COLUMN public.talentmatcher_cvs.github IS 'URL del perfil de GitHub';
COMMENT ON COLUMN public.talentmatcher_cvs.portfolio IS 'URL del portafolio';
COMMENT ON COLUMN public.talentmatcher_cvs.website IS 'URL del sitio web personal';
COMMENT ON COLUMN public.talentmatcher_cvs.experience_details IS 'Detalles de experiencia laboral (JSONB array)';
COMMENT ON COLUMN public.talentmatcher_cvs.skills_by_category IS 'Skills organizadas por categoría (JSONB object)';

-- Verificación
SELECT column_name, data_type, is_nullable
FROM information_schema.columns
WHERE table_name = 'talentmatcher_cvs'
  AND table_schema = 'public'
ORDER BY ordinal_position;

