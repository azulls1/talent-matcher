"""
Servicio para integración con OpenAI (GPT-3.5 y Embeddings)
"""
from openai import AsyncOpenAI
from app.core.config import settings
from app.models.schemas import CVAnalysis, JobDescription
from typing import List, Dict
import json
import logging
import re
from datetime import datetime
import httpx

logger = logging.getLogger(__name__)

# Timeout configuration for OpenAI calls (30 seconds)
_OPENAI_TIMEOUT = httpx.Timeout(30.0, connect=10.0)


class OpenAIServiceError(Exception):
    """Base exception for OpenAI service errors."""
    pass


class CVAnalysisError(OpenAIServiceError):
    """Raised when CV analysis fails."""
    pass


class JDAnalysisError(OpenAIServiceError):
    """Raised when job description analysis fails."""
    pass


class EmbeddingError(OpenAIServiceError):
    """Raised when embedding generation fails."""
    pass


def _sanitize_text(text: str) -> str:
    """
    Sanitize input text by stripping control characters to prevent prompt injection.
    Preserves normal whitespace (spaces, tabs, newlines).
    """
    if not text:
        return text
    # Remove control characters except \t, \n, \r
    return re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f-\x9f]', '', text)


def _extract_json(text: str) -> dict:
    """
    Robustly extract JSON from text that may contain markdown wrappers or extra text.

    Tries multiple strategies:
    1. Direct JSON parse
    2. Strip markdown code fences (```json, ```JSON, ``` json, ```)
    3. Regex extraction of JSON object pattern
    """
    # Strategy 1: Direct parse
    try:
        return json.loads(text.strip())
    except json.JSONDecodeError:
        pass

    # Strategy 2: Strip markdown code fences (case-insensitive, with optional whitespace)
    stripped = text.strip()
    # Match ```json, ```JSON, ``` json, ```Json, etc. at the start
    fence_pattern = re.compile(r'^```\s*[jJ][sS][oO][nN]?\s*\n?', re.MULTILINE)
    stripped = fence_pattern.sub('', stripped)
    # Also handle plain ``` at the start
    if stripped.startswith('```'):
        stripped = stripped[3:].lstrip('\n')
    # Remove trailing ```
    if stripped.rstrip().endswith('```'):
        stripped = stripped.rstrip()
        stripped = stripped[:-3].rstrip()
    try:
        return json.loads(stripped.strip())
    except json.JSONDecodeError:
        pass

    # Strategy 3: Regex for JSON object pattern (find first { ... } block)
    match = re.search(r'\{[\s\S]*\}', text)
    if match:
        try:
            return json.loads(match.group())
        except json.JSONDecodeError:
            pass

    # All strategies failed
    raise json.JSONDecodeError("Could not extract valid JSON from response", text, 0)


class OpenAIService:
    """Servicio para interactuar con OpenAI API"""

    def __init__(self):
        self.client = AsyncOpenAI(
            api_key=settings.OPENAI_API_KEY,
            timeout=_OPENAI_TIMEOUT,
        )
        self.embedding_model = "text-embedding-3-small"  # Modelo económico y eficiente
        self.chat_model = "gpt-3.5-turbo"  # Modelo para análisis de texto
        self.vision_model = "gpt-4o-mini"  # Modelo para análisis de imágenes (más económico)

    def _calculate_experience_from_dates(self, experience_details: List) -> int:
        """
        Calcula años de experiencia total desde el trabajo más antiguo hasta ahora.

        Busca fechas en formato: 2018-2023, Jan 2020 - Present, 2015 - Actualidad, etc.
        Encuentra la fecha más antigua y calcula años hasta hoy.

        Args:
            experience_details: Lista de experiencias laborales (strings o dicts)

        Returns:
            Años de experiencia calculados (redondeado) o None
        """
        try:
            current_year = datetime.now().year
            earliest_year = None

            # Patrones para detectar años (4 dígitos)
            year_pattern = r'\b(19\d{2}|20\d{2})\b'

            for exp in experience_details:
                # Si exp es un dict, extraer el campo 'dates'
                if isinstance(exp, dict):
                    dates_str = exp.get('dates', '')
                else:
                    dates_str = str(exp)

                # Buscar todos los años en el string
                years = re.findall(year_pattern, dates_str)

                if years:
                    # Convertir a enteros y encontrar el más antiguo
                    years_int = [int(y) for y in years if 1950 <= int(y) <= current_year]
                    if years_int:
                        min_year = min(years_int)
                        if earliest_year is None or min_year < earliest_year:
                            earliest_year = min_year

            if earliest_year:
                years_experience = current_year - earliest_year
                logger.info(f"[CV] Anios calculados desde fechas: {years_experience} (desde {earliest_year} hasta {current_year})")
                return years_experience
            else:
                logger.warning(f"[CV] No se encontraron fechas validas en experience_details")
                return None

        except Exception as e:
            logger.error(f"[CV] Error calculando experiencia desde fechas: {e}")
            return None

    async def analyze_cv(self, cv_text: str) -> CVAnalysis:
        """
        Analiza un CV usando GPT-3.5 y extrae información estructurada

        Args:
            cv_text: Texto completo del CV

        Returns:
            CVAnalysis con información estructurada

        Raises:
            CVAnalysisError: If the CV analysis fails
        """
        # Sanitize input
        cv_text = _sanitize_text(cv_text)

        try:
            prompt = f"""
Eres un experto analizador de CVs de CUALQUIER profesión e industria. Extrae TODA la información del siguiente CV en formato JSON.

ESTRUCTURA REQUERIDA:
{{
    "name": "nombre del candidato o null",
    "email": "email o null",
    "phone": "teléfono o null",
    "location": "ciudad/ubicación o null",
    "linkedin": "URL LinkedIn o null",
    "github": "URL GitHub o null",
    "portfolio": "URL portafolio o null",
    "website": "URL website o null",
    "skills": ["TODAS las habilidades, conocimientos y competencias que encuentres"],
    "experience_years": años_experiencia_total_número_o_null,
    "experience_details": [
        {{
            "title": "puesto/cargo",
            "company": "empresa",
            "dates": "período completo (ej: 2018-2023, Jan 2020 - Present, 2015 - Actualidad)",
            "description": "breve descripción"
        }}
    ],
    "education": ["títulos académicos completos"],
    "languages": ["idiomas con nivel si está especificado"],
    "certifications": ["certificaciones y licencias profesionales"],
    "summary": "resumen profesional breve (2-3 líneas)"
}}

CRÍTICO - Para "experience_years":
BUSCA ESPECÍFICAMENTE frases que indiquen AÑOS TOTALES de experiencia:
   "10 años de experiencia"
   "con 15 años de experiencia en..."
   "over 8 years of experience"
   "[X años]" o "[X years]" al inicio del CV
   "experiencia profesional de X años"

IGNORA completamente:
   Años de proyectos específicos ("7 years managing IT projects")
   Años en una empresa ("5 años en Microsoft")
   Rangos de fechas ("2018-2023")
   Años de una tarea específica

REGLA: Solo extrae el número que represente EXPERIENCIA TOTAL/GLOBAL del candidato.
Si NO encuentras años totales explícitos, déjalo en null - el sistema lo calculará después.

CRÍTICO - Para "experience_details":
DEBES extraer las FECHAS EXACTAS de cada trabajo:
   Incluye el período completo en "dates": "2018-2023", "Jan 2020 - Present", "2015 - Actualidad"
   Si dice "Actualidad", "Present", "Actual", "Presente" inclúyelo TAL CUAL
   Si solo hay año inicial sin final es el trabajo actual: "2020 - Present"

IMPORTANTE: Las fechas son CRÍTICAS para calcular experiencia total si no está explícita.

CRÍTICO - Para "skills":
SOLO extrae habilidades que REALMENTE APARECEN EN EL CV
NO inventes ni agregues habilidades que no veas explícitamente mencionadas
Lee el CV COMPLETO cuidadosamente antes de extraer

Tipos de habilidades que podrías encontrar (dependiendo del perfil):
- Habilidades técnicas (software, herramientas, lenguajes, equipos)
- Metodologías (Agile, Scrum, LEAN, Six Sigma, etc.)
- Certificaciones y sistemas específicos
- Habilidades de gestión y liderazgo
- Competencias blandas mencionadas explícitamente
- Conocimientos especializados del área

IMPORTANTE:
- Si el CV menciona "SAP", incluye "SAP"
- Si el CV NO menciona "Python", NO incluyas "Python"
- Si el CV dice "Project Management", incluye "Project Management"
- Si el CV NO dice "JavaScript", NO inventes "JavaScript"

REGLA DE ORO: Solo incluye lo que REALMENTE está escrito en el CV

CV COMPLETO (lee TODO con atención):
{cv_text[:10000]}

IMPORTANTE:
- Si un campo no existe, usa null (JSON null, no string)
- Para arrays vacíos usa []
- Incluye TODAS las skills mencionadas, sin importar la industria
- Adapta el análisis al perfil profesional que detectes
- Responde SOLO con JSON válido, sin markdown ni texto extra
"""

            response = await self.client.chat.completions.create(
                model=self.chat_model,
                messages=[
                    {
                        "role": "system",
                        "content": "Eres un asistente experto en análisis de CVs. Extraes TODA la información EXACTAMENTE como aparece. Respondes solo en formato JSON válido y completo. SIEMPRE extraes las mismas skills del mismo CV.",
                    },
                    {"role": "user", "content": prompt},
                ],
                temperature=0.0,  # MÁXIMO determinismo - mismo CV = mismas skills
                seed=42,  # Seed para máxima reproducibilidad
                max_tokens=2000,  # Más tokens para respuesta completa
            )

            result = response.choices[0].message.content.strip()

            # Log para debugging
            logger.info(f"[CV] Respuesta OpenAI (primeros 500 chars): {result[:500]}")

            # Robust JSON extraction
            data = _extract_json(result)

            # Log de skills detectadas
            logger.info(f"[CV] Skills en JSON: {len(data.get('skills', []))} detectadas")
            if data.get('skills'):
                logger.info(f"[CV] Primeras 10 skills: {data['skills'][:10]}")
                logger.info(f"[CV] TODAS las skills (para verificar consistencia): {sorted(data['skills'])}")

            # Asegurar que los campos obligatorios tengan valores por defecto si faltan
            defaults = {
                "name": None,
                "email": None,
                "phone": None,
                "location": None,
                "linkedin": None,
                "github": None,
                "portfolio": None,
                "website": None,
                "skills": [],
                "experience_years": None,
                "experience_details": [],
                "education": [],
                "languages": [],
                "certifications": [],
                "summary": ""
            }

            # Combinar defaults con data recibida
            for key, default_value in defaults.items():
                if key not in data or data[key] is None:
                    data[key] = default_value

            # IMPORTANTE: Convertir experience_details de objetos a strings
            if "experience_details" in data and isinstance(data["experience_details"], list):
                experience_strings = []
                for exp in data["experience_details"]:
                    if isinstance(exp, dict):
                        # Convertir objeto a string legible
                        title = exp.get("title", "")
                        company = exp.get("company", "")
                        dates = exp.get("dates", "")
                        description = exp.get("description", "")
                        exp_str = f"{title} en {company} ({dates}): {description}"
                        experience_strings.append(exp_str)
                    elif isinstance(exp, str):
                        experience_strings.append(exp)
                data["experience_details"] = experience_strings

            cv_analysis = CVAnalysis(**data)
            logger.info(f"[CV] CVAnalysis creado exitosamente con {len(cv_analysis.skills)} skills")

            # Si no hay experience_years, calcular desde fechas de trabajos
            if cv_analysis.experience_years is None and cv_analysis.experience_details:
                logger.info(f"[CV] experience_years es null, calculando desde fechas de trabajos...")
                calculated_years = self._calculate_experience_from_dates(cv_analysis.experience_details)
                if calculated_years:
                    cv_analysis.experience_years = calculated_years
                    logger.info(f"[CV] Experience actualizado: {calculated_years} anios (calculado desde fechas)")
                else:
                    logger.warning(f"[CV] No se pudo calcular experiencia desde fechas")

            return cv_analysis

        except json.JSONDecodeError as e:
            logger.error(f"[CV] ERROR parsing JSON from OpenAI: {e}")
            logger.error(f"[CV] Respuesta que causó el error: {result if 'result' in locals() else 'No disponible'}")
            raise CVAnalysisError(f"Failed to parse CV analysis response as JSON: {e}") from e
        except Exception as e:
            logger.error(f"[CV] ERROR analizando CV con OpenAI: {e}")
            logger.error(f"[CV] Respuesta que causó el error: {result if 'result' in locals() else 'No disponible'}")
            raise CVAnalysisError(f"Failed to analyze CV: {e}") from e

    async def analyze_job_description(self, jd_text: str) -> JobDescription:
        """
        Analiza una descripción de vacante usando GPT-3.5

        Args:
            jd_text: Texto de la descripción del puesto

        Returns:
            JobDescription con información estructurada

        Raises:
            JDAnalysisError: If the job description analysis fails
        """
        # Sanitize input
        jd_text = _sanitize_text(jd_text)

        try:
            prompt = f"""
Analiza la siguiente descripción de vacante de CUALQUIER industria y extrae la información en formato JSON:
{{
    "required_skills": ["TODAS las habilidades, conocimientos y competencias REQUERIDAS"],
    "preferred_skills": ["habilidades DESEABLES o NICE-TO-HAVE"],
    "experience_required": número_mínimo_de_años_o_null_si_no_se_especifica,
    "education_required": ["títulos académicos requeridos"],
    "responsibilities": ["responsabilidades principales del puesto"],
    "summary": "resumen breve del puesto (1-2 líneas)"
}}

INSTRUCCIÓN CRÍTICA:
SOLO extrae habilidades que REALMENTE se mencionan en la descripción de la vacante.
NO inventes ni agregues habilidades que no estén explícitamente escritas.

QUÉ EXTRAER:
- required_skills: Habilidades REQUERIDAS explícitamente mencionadas
- preferred_skills: Habilidades DESEABLES o "nice to have" mencionadas
- Pueden ser de CUALQUIER tipo: técnicas, blandas, metodologías, herramientas, certificaciones

EJEMPLOS:
- Si la vacante dice "SAP requerido", incluye "SAP" en required_skills
- Si NO menciona "Python", NO lo incluyas
- Si dice "deseable conocimiento de Scrum", incluye "Scrum" en preferred_skills
- Si NO dice "JavaScript", NO lo inventes

CRÍTICO - Para "experience_required":

INSTRUCCIÓN ABSOLUTA:
1. BUSCA TODAS las menciones de "X+ years", "X años", "Minimum X years", "At least X years"
2. SI encuentras UNA O MÁS menciones de años de experiencia, SIEMPRE devuelve el NÚMERO MÁS ALTO
3. NO importa el contexto o área específica - USA EL MAYOR NÚMERO
4. SOLO devuelve null si NO HAY NINGUNA mención de años de experiencia

EJEMPLOS REALES:
"2+ years as Scrum Master" Y "4+ years in Agile" -> RESPUESTA: 4 (el mayor)
"Experiencia 5 años en proyectos" -> RESPUESTA: 5
"Mínimo 3 años" Y "5 años preferidos" -> RESPUESTA: 5 (el mayor)
"At least 2 years" Y "4+ years preferred" -> RESPUESTA: 4 (el mayor)
"3-5 años" -> RESPUESTA: 5 (toma el mayor del rango)

IGNORA (no son experiencia del candidato):
- "160 años de Santander" (historia de empresa)
- "más de 40 países" (cobertura)
- Fechas (2020-2023)

REGLA DE ORO:
- Encuentra TODOS los números de años relacionados con experiencia
- Devuelve el MAYOR
- Si NO hay ninguno, devuelve null

Descripción de Vacante:
{jd_text[:3000]}

Responde SOLO con el JSON, sin texto adicional.
"""

            response = await self.client.chat.completions.create(
                model=self.chat_model,
                messages=[
                    {
                        "role": "system",
                        "content": "Eres un asistente experto en análisis de descripciones de trabajo. Respondes solo en formato JSON válido. SIEMPRE extraes las mismas skills de la misma vacante.",
                    },
                    {"role": "user", "content": prompt},
                ],
                temperature=0.0,  # MÁXIMO determinismo - misma vacante = mismas skills
                seed=42,  # Seed para máxima reproducibilidad
                max_tokens=1000,
            )

            result = response.choices[0].message.content.strip()

            # LOG CRÍTICO: Ver respuesta RAW de GPT
            logger.info(f"[JD] Respuesta RAW de GPT (primeros 800 chars): {result[:800]}")

            # Robust JSON extraction
            data = _extract_json(result)

            # Log de skills de vacante detectadas
            logger.info(f"[JD] Required skills: {len(data.get('required_skills', []))} detectadas")
            logger.info(f"[JD] TODAS las required_skills (para verificar consistencia): {sorted(data.get('required_skills', []))}")
            logger.info(f"[JD] Experience_required RAW de GPT: {data.get('experience_required')}")

            # Asegurar que experience_required sea int o None
            if "experience_required" in data:
                try:
                    exp = data["experience_required"]
                    if isinstance(exp, str):
                        # Extraer TODOS los números de strings como "3-5" o "2+ y 4+"
                        numbers = re.findall(r'\d+', exp)
                        # Tomar el MAYOR número si hay múltiples (ej: "3-5" -> 5)
                        data["experience_required"] = max([int(n) for n in numbers]) if numbers else None
                except Exception:
                    data["experience_required"] = None

            return JobDescription(**data)

        except json.JSONDecodeError as e:
            logger.error(f"[JD] ERROR parsing JSON from OpenAI: {e}")
            logger.error(f"[JD] Respuesta que causó el error: {result if 'result' in locals() else 'No disponible'}")
            raise JDAnalysisError(f"Failed to parse job description analysis response as JSON: {e}") from e
        except Exception as e:
            logger.error(f"Error analizando JD con OpenAI: {e}")
            raise JDAnalysisError(f"Failed to analyze job description: {e}") from e

    async def generate_embedding(self, text: str) -> List[float]:
        """
        Genera embedding de un texto usando OpenAI

        Args:
            text: Texto a convertir en embedding

        Returns:
            Vector de embedding (lista de floats)

        Raises:
            EmbeddingError: If embedding generation fails
        """
        try:
            # Limitar texto a 8000 caracteres (límite del modelo)
            text = text[:8000]

            response = await self.client.embeddings.create(
                model=self.embedding_model, input=text
            )

            return response.data[0].embedding

        except Exception as e:
            logger.error(f"Error generando embedding: {e}")
            raise EmbeddingError(f"Failed to generate embedding: {e}") from e

    async def analyze_images_for_skills(self, images_base64: List[str]) -> List[str]:
        """
        Analiza imágenes del CV (logotipos, iconos) para identificar herramientas y tecnologías

        Args:
            images_base64: Lista de imágenes en formato base64

        Returns:
            Lista de habilidades/herramientas detectadas en las imágenes
        """
        if not images_base64:
            return []

        detected_skills = []

        try:
            # Analizar TODAS las imágenes (hasta 10) para máxima detección
            for idx, img_base64 in enumerate(images_base64[:10]):
                try:
                    logger.info(f"Analizando imagen {idx + 1}/{min(len(images_base64), 10)} con GPT-4o Vision...")

                    response = await self.client.chat.completions.create(
                        model="gpt-4o",  # Modelo completo para mejor detección
                        messages=[
                            {
                                "role": "system",
                                "content": "Eres un experto en identificar logotipos, iconos y texto de habilidades en CVs de CUALQUIER profesión e industria. Tu especialidad es reconocer logos pequeños, símbolos, texto de skills, sin importar si son de tecnología, medicina, diseño, finanzas, etc. Nunca inventes cosas que no veas."
                            },
                            {
                                "role": "user",
                                "content": [
                                    {
                                        "type": "text",
                                        "text": """Analiza CUIDADOSAMENTE esta imagen de un CV e identifica TODOS los logotipos, iconos, símbolos o TEXTO de habilidades/herramientas/conocimientos que veas.

INSTRUCCIÓN CRÍTICA:
SOLO identifica logos, iconos o TEXTO que REALMENTE veas en la imagen.
NO inventes ni sugieras tecnologías que no estén visibles.

QUÉ BUSCAR:
- LOGOS reconocibles (ej: logo de SAP, Adobe, Microsoft, etc.)
- ICONOS de software o herramientas
- TEXTO visible en secciones como "Skills", "Habilidades", "Conocimientos", "Herramientas"
- Nombres de tecnologías, metodologías, software escritos en la imagen

REGLAS ESTRICTAS:
- Si ves el logo o texto "SAP", responde "SAP"
- Si NO ves "Python" en ningún lado, NO incluyas "Python"
- Si dudas si algo está o no, NO lo incluyas
- Si ves "Scrum Master", incluye "Scrum"
- Si NO ves ningún lenguaje de programación, NO inventes ninguno

POSIBLES TIPOS DE SKILLS (solo si las VES):
- Software empresarial: SAP, Oracle, Salesforce, etc.
- Herramientas de diseño: Photoshop, Illustrator, Figma, etc.
- Lenguajes de programación: Python, Java, JavaScript, etc.
- Metodologías: Agile, Scrum, LEAN, Six Sigma, etc.
- Herramientas de análisis: Power BI, Tableau, Excel, etc.
- Certificaciones visibles en la imagen
- CUALQUIER otra habilidad que esté EXPLÍCITAMENTE escrita o con logo visible

Responde SOLO con nombres separados por comas (sin números, sin "Logo de"):
SAP, Scrum, LEAN, Project Management

Si NO ves NINGUNA habilidad/tecnología, responde: NINGUNA"""
                                    },
                                    {
                                        "type": "image_url",
                                        "image_url": {
                                            "url": f"data:image/png;base64,{img_base64}",
                                            "detail": "high"  # ALTA resolución para detectar logos pequeños
                                        }
                                    }
                                ]
                            }
                        ],
                        max_tokens=500,  # Más tokens para listas largas
                        temperature=0.0,  # MÁXIMO DETERMINISMO - misma imagen = mismas skills
                        seed=42  # Seed para máxima reproducibilidad
                    )

                    result = response.choices[0].message.content.strip()

                    if result and result != "NINGUNA":
                        # Separar por comas y limpiar
                        skills = [skill.strip() for skill in result.split(',') if skill.strip()]
                        detected_skills.extend(skills)
                        logger.info(f"Detectadas en imagen {idx + 1}: {', '.join(skills)}")
                    else:
                        logger.info(f"No se detectaron tecnologías en imagen {idx + 1}")

                except Exception as img_error:
                    logger.warning(f"Error analizando imagen {idx + 1}: {img_error}")
                    continue

            # Eliminar duplicados manteniendo el orden
            unique_skills = []
            seen = set()
            for skill in detected_skills:
                skill_lower = skill.lower()
                if skill_lower not in seen:
                    seen.add(skill_lower)
                    unique_skills.append(skill)

            if unique_skills:
                logger.info(f"Total de tecnologías detectadas en imágenes: {len(unique_skills)}")
                logger.info(f"Tecnologías: {', '.join(unique_skills)}")
            else:
                logger.info("No se detectaron tecnologías en las imágenes del CV")

            return unique_skills

        except Exception as e:
            logger.error(f"Error analizando imágenes con GPT-4 Vision: {e}")
            return []

    async def generate_recommendations(
        self, cv_analysis: CVAnalysis, jd_analysis: JobDescription, score: float
    ) -> List[str]:
        """
        Genera recomendaciones personalizadas usando GPT-3.5

        Args:
            cv_analysis: Análisis del CV
            jd_analysis: Análisis de la vacante
            score: Score de afinidad calculado

        Returns:
            Lista de recomendaciones
        """
        try:
            prompt = f"""
Basándote en este análisis de CV y vacante, genera 3-5 recomendaciones específicas:

CV:
- Skills: {', '.join(cv_analysis.skills[:10])}
- Experiencia: {cv_analysis.experience_years} años
- Educación: {', '.join(cv_analysis.education)}

Vacante:
- Skills requeridas: {', '.join(jd_analysis.required_skills[:10])}
- Experiencia requerida: {jd_analysis.experience_required} años
- Skills deseables: {', '.join(jd_analysis.preferred_skills[:5])}

Score de afinidad: {score:.2f}

Genera recomendaciones en formato JSON:
{{
    "recommendations": ["recomendación 1", "recomendación 2", ...]
}}

Enfócate en:
- Skills que faltan
- Certificaciones sugeridas
- Áreas de mejora
- Fortalezas a destacar
"""

            response = await self.client.chat.completions.create(
                model=self.chat_model,
                messages=[
                    {
                        "role": "system",
                        "content": "Eres un consultor de carrera experto. Respondes solo en JSON.",
                    },
                    {"role": "user", "content": prompt},
                ],
                temperature=0.5,
                max_tokens=500,
            )

            result = response.choices[0].message.content.strip()
            data = _extract_json(result)
            return data.get("recommendations", [])

        except Exception as e:
            logger.error(f"Error generando recomendaciones: {e}")
            return [
                "Revisa las habilidades requeridas y compáralas con tu experiencia",
                "Considera obtener certificaciones relevantes",
                "Destaca tu experiencia en áreas clave de la vacante",
            ]

    async def generate_executive_summary(
        self,
        cv_analysis: CVAnalysis,
        jd_analysis: JobDescription,
        final_score: float,
        keywords_score: float,
        semantic_score: float,
        experience_score: float
    ) -> str:
        """
        Genera un resumen ejecutivo persuasivo del candidato para esta vacante específica

        Args:
            cv_analysis: Análisis del CV
            jd_analysis: Análisis de la vacante
            final_score: Score final de matching
            keywords_score: Score de coincidencia de habilidades
            semantic_score: Score de similitud semántica
            experience_score: Score de experiencia

        Returns:
            Resumen ejecutivo en formato texto (2-3 párrafos)
        """
        try:
            # Determinar nivel de match
            if final_score >= 0.80:
                match_level = "EXCELENTE"
            elif final_score >= 0.65:
                match_level = "MUY BUENO"
            elif final_score >= 0.50:
                match_level = "BUENO"
            else:
                match_level = "MODERADO"

            # Identificar top skills que coinciden
            cv_skills_set = set([s.lower() for s in cv_analysis.skills[:15]])
            jd_required_set = set([s.lower() for s in jd_analysis.required_skills[:10]])
            matching_skills = cv_skills_set.intersection(jd_required_set)

            prompt = f"""
Eres un reclutador senior experto. Escribe un resumen ejecutivo profesional y persuasivo sobre este candidato para esta vacante específica.

CANDIDATO:
- Nombre: {cv_analysis.name or "Candidato"}
- Experiencia: {cv_analysis.experience_years} años
- Top Skills: {', '.join(cv_analysis.skills[:10])}
- Resumen original: {cv_analysis.summary[:200]}...

VACANTE:
- Skills requeridas: {', '.join(jd_analysis.required_skills[:8])}
- Skills deseables: {', '.join(jd_analysis.preferred_skills[:5]) if jd_analysis.preferred_skills else "N/A"}
- Experiencia requerida: {jd_analysis.experience_required} años

ANÁLISIS DE MATCH:
- Score Final: {final_score:.0%} ({match_level})
- Coincidencia de Habilidades: {keywords_score:.0%}
- Afinidad Semántica: {semantic_score:.0%}
- Experiencia: {experience_score:.0%}

INSTRUCCIONES:
1. Escribe 2-3 párrafos profesionales (150-200 palabras total)
2. ENFÓCATE EN: Por qué este candidato es valioso para ESTA vacante específica
3. Destaca sus fortalezas más relevantes para el puesto
4. Menciona experiencia clave que lo hace un buen fit
5. Si el score es alto, sé entusiasta pero profesional
6. Si el score es moderado, sé objetivo y menciona potencial
7. NO menciones debilidades ni lo que le falta
8. USA lenguaje persuasivo pero factual

IMPORTANTE: Responde SOLO con el resumen ejecutivo en texto plano, sin JSON ni formateo.
"""

            response = await self.client.chat.completions.create(
                model=self.chat_model,
                messages=[
                    {
                        "role": "system",
                        "content": "Eres un reclutador senior experto con 15+ años de experiencia. Escribes resúmenes ejecutivos profesionales y persuasivos."
                    },
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,  # Más creatividad para lenguaje persuasivo
                max_tokens=400,
                seed=42  # Consistencia
            )

            executive_summary = response.choices[0].message.content.strip()

            # Remover formateo markdown si existe
            if executive_summary.startswith("```"):
                lines = executive_summary.split("\n")
                executive_summary = "\n".join(lines[1:-1])

            logger.info(f"Resumen ejecutivo generado ({len(executive_summary)} caracteres)")
            return executive_summary

        except Exception as e:
            logger.error(f"Error generando resumen ejecutivo: {e}")
            # Fallback: usar el resumen original del CV
            return cv_analysis.summary or f"{cv_analysis.name or 'Este candidato'} cuenta con {cv_analysis.experience_years} años de experiencia y habilidades en {', '.join(cv_analysis.skills[:3])}."
