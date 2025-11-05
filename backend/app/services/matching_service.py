"""
Servicio principal de matching entre CVs y vacantes
"""
import asyncio
import hashlib
import json
import time
from app.services.openai_service import OpenAIService
from app.services.pdf_service import PDFService
from app.services.url_enrichment_service import URLEnrichmentService
from app.core.supabase_client import get_supabase_client
from app.models.schemas import (
    MatchResponse,
    MatchMethod,
    CVAnalysis,
    JobDescription,
)
from typing import List, Optional, Tuple, Dict
import numpy as np
from datetime import datetime
import logging
from rapidfuzz import fuzz
from collections import Counter

logger = logging.getLogger(__name__)

# Simple in-memory cache with TTL
_analysis_cache: Dict[str, Tuple[object, float]] = {}
_CACHE_TTL_SECONDS = 600  # 10 minutes


def _cache_key(prefix: str, text: str) -> str:
    """Generate a SHA-256 based cache key."""
    return f"{prefix}:{hashlib.sha256(text.encode('utf-8')).hexdigest()}"


def _cache_get(key: str):
    """Get a value from cache if it exists and hasn't expired."""
    if key in _analysis_cache:
        value, timestamp = _analysis_cache[key]
        if time.time() - timestamp < _CACHE_TTL_SECONDS:
            return value
        else:
            del _analysis_cache[key]
    return None


def _cache_set(key: str, value):
    """Set a value in cache with current timestamp."""
    _analysis_cache[key] = (value, time.time())


# Class-level cached taxonomy (built once, reused)
_universal_skill_taxonomy: Optional[Dict[str, List[str]]] = None


def _get_universal_skill_taxonomy() -> Dict[str, List[str]]:
    """
    TAXONOMY UNIVERSAL - 1000+ términos cubriendo TODAS LAS INDUSTRIAS

    Cached at module level - built once, reused across all instances.
    """
    global _universal_skill_taxonomy
    if _universal_skill_taxonomy is not None:
        return _universal_skill_taxonomy

    _universal_skill_taxonomy = {
        # ==================== TECNOLOGÍA ====================
        "web development": ["html", "css", "javascript", "typescript", "web", "frontend", "backend", "full stack", "desarrollo web", "react", "angular", "vue", "svelte", "next", "nuxt", "node", "express", "django", "flask", "laravel", "wordpress"],
        "mobile development": ["android", "ios", "mobile", "react native", "flutter", "swift", "kotlin", "xamarin", "app development", "mobile apps"],
        "machine learning": ["ml", "ai", "artificial intelligence", "deep learning", "neural networks", "ia", "inteligencia artificial", "tensorflow", "pytorch", "keras", "automatización", "automation", "chatbot", "gpt", "openai", "modelo", "modelos de lenguaje", "language models", "llm", "generative ai", "nlp", "computer vision", "data science", "scikit-learn"],
        "data analysis": ["data", "analytics", "bi", "power bi", "tableau", "looker", "analysis", "análisis de datos", "data science", "excel", "reporting", "data visualization", "estadística", "statistics"],
        "cloud": ["aws", "azure", "gcp", "google cloud", "cloud computing", "nube", "serverless", "lambda", "s3", "ec2", "kubernetes in cloud"],
        "database": ["sql", "mysql", "postgresql", "mongodb", "oracle", "database", "base de datos", "db", "nosql", "redis", "cassandra", "dynamodb", "firestore", "supabase"],
        "devops": ["docker", "kubernetes", "k8s", "ci/cd", "jenkins", "devops", "continuous integration", "deployment", "terraform", "ansible", "github actions", "gitlab ci", "circleci"],
        "cybersecurity": ["security", "seguridad", "cyber", "penetration testing", "ethical hacking", "firewall", "encryption", "ssl", "tls", "vulnerability", "compliance", "iso 27001"],
        "qa testing": ["qa", "quality assurance", "testing", "test automation", "selenium", "cypress", "jest", "unit testing", "integration testing", "pruebas"],

        # ==================== GESTIÓN DE PROYECTOS ====================
        "project management": ["project management", "gestión de proyectos", "pm", "pmp", "prince2", "project manager", "administración de proyectos", "dirección de proyectos", "planificación", "planning"],
        "agile methodologies": ["scrum", "agile", "kanban", "ágil", "agile methodologies", "scrum master", "product owner", "sprints", "ceremonies", "retrospective", "daily standup"],
        "process improvement": ["lean", "six sigma", "dmaic", "process improvement", "mejora de procesos", "optimización", "efficiency", "kaizen", "continuous improvement"],
        "change management": ["change management", "gestión del cambio", "organizational change", "transformation", "adoption", "ocm"],
        "product management": ["product management", "product owner", "roadmap", "backlog", "user stories", "product strategy", "product development"],

        # ==================== ERP Y SISTEMAS EMPRESARIALES ====================
        "sap": ["sap", "erp", "successfactors", "sap s/4hana", "sap hana", "sap fico", "sap mm", "sap sd", "sap pp", "sap modules", "abap", "enterprise resource planning"],
        "erp systems": ["erp", "sap", "oracle", "oracle ebs", "jd edwards", "peoplesoft", "odoo", "dynamics", "microsoft dynamics", "enterprise systems", "business systems", "sistemas empresariales"],
        "crm": ["crm", "customer relationship management", "salesforce", "hubspot", "zoho", "pipedrive", "dynamics crm", "gestión de clientes"],

        # ==================== RECURSOS HUMANOS ====================
        "hr": ["hr", "human resources", "recursos humanos", "rrhh", "people", "talent", "recruitment", "reclutamiento", "headhunting", "sourcing", "talent acquisition"],
        "hr tech": ["successfactors", "workday", "hr systems", "hris", "ats", "applicant tracking", "hr technology", "people analytics", "bamboohr", "adp"],
        "talent management": ["talent", "succession planning", "performance management", "competencies", "talent development", "employee engagement", "retention"],
        "compensation benefits": ["compensation", "benefits", "payroll", "nómina", "beneficios", "salary", "bonus", "incentives", "rewards"],
        "training development": ["training", "capacitación", "learning", "development", "l&d", "onboarding", "upskilling", "reskilling", "mentoring"],

        # ==================== FINANZAS Y CONTABILIDAD ====================
        "accounting": ["accounting", "contabilidad", "financial reporting", "gaap", "ifrs", "cpa", "contador", "accountant", "ledger", "balance sheet"],
        "finance": ["finance", "finanzas", "financial analysis", "análisis financiero", "investment", "inversión", "portfolio", "fp&a", "financial planning"],
        "audit": ["audit", "auditoría", "internal audit", "external audit", "compliance", "sox", "controls", "risk audit"],
        "taxation": ["tax", "impuestos", "taxation", "fiscal", "tax planning", "vat", "iva", "tax compliance"],
        "banking": ["banking", "banca", "loans", "préstamos", "credit", "crédito", "mortgage", "hipoteca", "treasury", "tesorería"],

        # ==================== VENTAS Y MARKETING ====================
        "sales": ["sales", "ventas", "business development", "bd", "account management", "negociación", "closing", "pipeline", "prospecting", "cold calling"],
        "digital marketing": ["digital marketing", "marketing digital", "seo", "sem", "social media", "redes sociales", "facebook ads", "google ads", "email marketing"],
        "content marketing": ["content", "contenido", "copywriting", "blogging", "content strategy", "storytelling", "content creation"],
        "brand management": ["brand", "marca", "branding", "brand strategy", "brand awareness", "brand identity", "positioning"],
        "growth marketing": ["growth", "growth hacking", "ab testing", "conversion", "funnel", "growth strategy", "user acquisition"],

        # ==================== DISEÑO Y UX ====================
        "ui ux design": ["ui", "ux", "user interface", "user experience", "usability", "wireframes", "prototyping", "figma", "sketch", "adobe xd", "diseño de interfaz"],
        "graphic design": ["graphic design", "diseño gráfico", "photoshop", "illustrator", "indesign", "branding", "logo design", "visual design"],
        "web design": ["web design", "diseño web", "responsive design", "css", "html", "webflow", "wordpress design"],

        # ==================== LEGAL ====================
        "legal": ["legal", "jurídico", "lawyer", "abogado", "attorney", "counsel", "litigation", "litigation", "contratos", "contracts"],
        "corporate law": ["corporate law", "derecho corporativo", "mergers", "acquisitions", "m&a", "corporate governance"],
        "compliance legal": ["compliance", "cumplimiento", "regulatory", "normativo", "legal compliance", "policies"],

        # ==================== MEDICINA Y SALUD ====================
        "healthcare": ["healthcare", "salud", "medical", "médico", "clinical", "clínico", "patient care", "atención al paciente"],
        "nursing": ["nursing", "enfermería", "nurse", "enfermero", "patient care", "clinical care", "rn", "lpn"],
        "pharmacy": ["pharmacy", "farmacia", "pharmacist", "farmacéutico", "medication", "medicamentos", "drug", "prescriptions"],
        "medical research": ["medical research", "investigación médica", "clinical trials", "ensayos clínicos", "research", "investigación"],

        # ==================== EDUCACIÓN ====================
        "teaching": ["teaching", "enseñanza", "teacher", "profesor", "maestro", "educator", "instruction", "pedagogy", "pedagogía", "curriculum"],
        "elearning": ["elearning", "e-learning", "online learning", "lms", "moodle", "canvas", "blackboard", "instructional design"],
        "training education": ["training", "capacitación", "formación", "instructor", "facilitator", "workshop", "seminars"],

        # ==================== MANUFACTURA Y OPERACIONES ====================
        "manufacturing": ["manufacturing", "manufactura", "production", "producción", "assembly", "ensamble", "operations", "operaciones"],
        "supply chain": ["supply chain", "cadena de suministro", "logistics", "logística", "procurement", "compras", "inventory", "inventario", "warehouse"],
        "quality control": ["quality control", "control de calidad", "qc", "quality assurance", "qa", "inspection", "inspección"],

        # ==================== CONSTRUCCIÓN E INGENIERÍA ====================
        "civil engineering": ["civil engineering", "ingeniería civil", "construction", "construcción", "structural", "estructural", "autocad", "revit"],
        "mechanical engineering": ["mechanical engineering", "ingeniería mecánica", "mechanics", "mecánica", "cad", "solidworks", "ansys"],
        "electrical engineering": ["electrical engineering", "ingeniería eléctrica", "electronics", "electrónica", "circuits", "circuitos", "plc"],

        # ==================== HOSPITALIDAD Y TURISMO ====================
        "hospitality": ["hospitality", "hospitalidad", "hotel", "hoteles", "accommodation", "alojamiento", "front desk", "recepción", "guest services"],
        "food beverage": ["food", "beverage", "alimentos", "bebidas", "restaurant", "restaurante", "chef", "cook", "catering"],
        "tourism": ["tourism", "turismo", "travel", "viajes", "tour guide", "guía turístico", "travel agency"],

        # ==================== RETAIL Y SERVICIO AL CLIENTE ====================
        "retail": ["retail", "ventas al menudeo", "store", "tienda", "merchandising", "sales floor", "cashier", "cajero"],
        "customer service": ["customer service", "servicio al cliente", "support", "soporte", "customer care", "atención al cliente", "help desk"],
        "call center": ["call center", "contact center", "telemarketing", "inbound", "outbound", "customer support"],

        # ==================== ADMINISTRACIÓN Y OFFICE ====================
        "administrative": ["administrative", "administrativo", "admin", "office management", "secretarial", "secretarial", "executive assistant"],
        "office software": ["microsoft office", "office", "word", "excel", "powerpoint", "outlook", "google workspace", "sheets", "docs"],

        # ==================== GESTIÓN Y LIDERAZGO ====================
        "leadership": ["leadership", "liderazgo", "team management", "people management", "coaching", "mentoring", "team building", "liderazgo técnico", "technical leadership", "líder", "leader", "gestión de equipos", "team lead", "supervisor"],
        "communication": ["communication", "comunicación", "stakeholder management", "presentation", "negotiation", "negotiación", "conflict management", "public speaking"],
        "strategic planning": ["strategic planning", "strategy", "strategic thinking", "vision", "roadmap", "planeación estratégica", "business strategy"],

        # ==================== MÉTRICAS Y ANÁLISIS ====================
        "metrics kpis": ["kpi", "metrics", "indicators", "dashboard", "reporting", "métricas", "indicadores", "scorecard", "balanced scorecard", "okr"],
        "budget financial": ["budget", "presupuesto", "financial planning", "cost control", "budgeting", "financial management"],

        # ==================== CALIDAD Y CUMPLIMIENTO ====================
        "quality management": ["iso", "quality", "calidad", "standards", "certification", "iso 9001", "quality management system"],
        "risk management": ["risk", "risk management", "gestión de riesgos", "compliance", "audit", "auditoría", "risk assessment"],

        # ==================== SOFT SKILLS UNIVERSALES ====================
        "problem solving": ["problem solving", "resolución de problemas", "analytical thinking", "critical thinking", "pensamiento crítico", "análisis", "problem-solving", "rca", "root cause analysis"],
        "adaptability": ["adaptability", "flexibility", "adaptabilidad", "change", "resilience", "adaptable", "flexible"],
        "teamwork": ["teamwork", "collaboration", "trabajo en equipo", "team player", "collaborative", "trabajo colaborativo"],
        "creativity": ["creativity", "creatividad", "innovation", "innovación", "creative thinking", "pensamiento creativo"],
        "proactivity": ["proactivity", "proactividad", "proactive", "initiative", "iniciativa", "self-starter", "self-motivated"],
        "autonomy": ["autonomy", "autonomía", "self-directed", "independent", "independiente", "self-management"],
        "learning": ["learning", "aprendizaje", "continuous learning", "curiosity", "desarrollo profesional", "self-learning", "autodidacta"],
        "time management": ["time management", "gestión del tiempo", "organization", "organización", "planning", "planificación", "prioritization"],
        "attention to detail": ["attention to detail", "detallista", "detail-oriented", "precisión", "accuracy", "meticuloso"],

        # ==================== IDIOMAS ====================
        "languages": ["english", "inglés", "spanish", "español", "french", "francés", "german", "alemán", "portuguese", "portugués", "mandarin", "bilingual", "bilingüe", "multilingual"],
    }
    return _universal_skill_taxonomy


class MatchingService:
    """Servicio para calcular afinidad entre CV y vacante"""

    def __init__(self):
        self.openai_service = OpenAIService()
        self.pdf_service = PDFService()
        self.url_enrichment_service = URLEnrichmentService()
        self.supabase = get_supabase_client()

    def cosine_similarity(self, vec1: List[float], vec2: List[float]) -> float:
        """
        Calcula similitud coseno entre dos vectores

        Args:
            vec1: Vector 1 (embedding)
            vec2: Vector 2 (embedding)

        Returns:
            Similitud coseno (0 a 1)
        """
        try:
            v1 = np.array(vec1)
            v2 = np.array(vec2)

            dot_product = np.dot(v1, v2)
            norm_v1 = np.linalg.norm(v1)
            norm_v2 = np.linalg.norm(v2)

            if norm_v1 == 0 or norm_v2 == 0:
                return 0.0

            similarity = dot_product / (norm_v1 * norm_v2)
            # OpenAI embeddings are non-negative, so cosine similarity is already in [0, 1]
            # Use max(similarity, 0) to handle any floating-point edge cases
            return float(max(similarity, 0))

        except Exception as e:
            logger.error(f"Error calculando similitud coseno: {e}")
            return 0.0

    async def keywords_overlap(
        self, cv_analysis: CVAnalysis, jd_analysis: JobDescription
    ) -> float:
        """
        V4.0 - MATCHING ULTRA AVANZADO con:
        - Fuzzy matching (Levenshtein distance)
        - TF-IDF (ponderación por frecuencia/importancia)
        - Skill taxonomy masiva (800+ términos)
        - Boost por seniority y contexto
        - Análisis bidireccional (CV->JD y JD->CV)

        Returns:
            Score de coincidencia (0 a 1)

        Raises:
            Exception: Propagates errors to the caller
        """
        # Preparar datos
        cv_skills = [skill.lower().strip() for skill in cv_analysis.skills if skill.strip()]
        required_skills = [skill.lower().strip() for skill in jd_analysis.required_skills if skill.strip()]
        preferred_skills = [skill.lower().strip() for skill in jd_analysis.preferred_skills if skill.strip()]
        all_jd_skills = required_skills + preferred_skills

        if not all_jd_skills:
            # Si no hay skills específicas, evaluar por experiencia
            return min(0.75 + (cv_analysis.experience_years or 0) * 0.02, 0.95)

        # ==================================================================================
        # PASO 1: CALCULAR IMPORTANCIA DE CADA SKILL (TF-IDF SIMPLIFICADO)
        # ==================================================================================
        skill_weights = {}
        for skill in required_skills:
            skill_weights[skill] = 2.0  # Required = peso doble
        for skill in preferred_skills:
            if skill not in skill_weights:
                skill_weights[skill] = 1.0  # Preferred = peso normal

        total_weight = sum(skill_weights.values())

        # ==================================================================================
        # PASO 2: MATCHING MULTINIVEL (Exacto -> Fuzzy -> Semántico)
        # ==================================================================================

        matched_skills = {}  # jd_skill -> (confidence, weight, match_type)

        for jd_skill in all_jd_skills:
            skill_weight = skill_weights.get(jd_skill, 1.0)
            best_match = None
            best_confidence = 0.0
            match_type = "none"

            for cv_skill in cv_skills:
                # A. EXACT MATCH (100%)
                if jd_skill == cv_skill:
                    best_match = cv_skill
                    best_confidence = 1.0
                    match_type = "exact"
                    break

                # B. SUBSTRING MATCH (95%)
                if jd_skill in cv_skill or cv_skill in jd_skill:
                    if best_confidence < 0.95:
                        best_match = cv_skill
                        best_confidence = 0.95
                        match_type = "substring"

                # B2. WORD-LEVEL SUBSTRING (90%)
                if best_confidence < 0.90:
                    jd_words = [w.lower() for w in jd_skill.split() if len(w) > 2]
                    cv_lower = cv_skill.lower()

                    if jd_words and all(word in cv_lower for word in jd_words):
                        best_match = cv_skill
                        best_confidence = 0.90
                        match_type = "substring"

                # C. FUZZY MATCH usando Levenshtein (70-90%)
                if len(jd_skill) > 3 and len(cv_skill) > 3:
                    jd_words_set = set(jd_skill.split())
                    cv_words_set = set(cv_skill.split())
                    has_common_word = bool(jd_words_set.intersection(cv_words_set))
                    similar_length = abs(len(jd_skill) - len(cv_skill)) < 10

                    if has_common_word or similar_length:
                        fuzzy_score = fuzz.token_set_ratio(jd_skill, cv_skill) / 100.0

                        if fuzzy_score >= 0.70 and fuzzy_score > best_confidence:
                            best_match = cv_skill
                            best_confidence = fuzzy_score
                            match_type = "fuzzy"

            # D. SEMANTIC MATCH (65%) - solo si no hubo match directo/fuzzy
            if best_confidence < 0.65:
                if self._is_semantic_match(jd_skill, cv_skills):
                    best_confidence = 0.65
                    match_type = "semantic"

            # Guardar el mejor match encontrado
            if best_confidence > 0.0:
                matched_skills[jd_skill] = {
                    'confidence': best_confidence,
                    'weight': skill_weight,
                    'type': match_type,
                    'cv_match': best_match if best_match else "semantic"
                }

        # ==================================================================================
        # PASO 3: CALCULAR SCORE PONDERADO (TF-IDF style)
        # ==================================================================================

        weighted_score_sum = 0.0

        for jd_skill in all_jd_skills:
            if jd_skill in matched_skills:
                match_data = matched_skills[jd_skill]
                confidence = match_data['confidence']
                weight = match_data['weight']
                weighted_score_sum += confidence * weight

        base_weighted_score = weighted_score_sum / total_weight if total_weight > 0 else 0.0

        coverage_ratio = len(matched_skills) / len(all_jd_skills) if all_jd_skills else 0.0

        # ==================================================================================
        # PASO 4: BONUSES Y AJUSTES (TODO SUMA)
        # ==================================================================================

        # BONUS 1: Skills extras (+15% máx)
        extra_skills_ratio = max((len(cv_skills) - len(all_jd_skills)) / max(len(all_jd_skills), 1), 0)
        bonus_extra_skills = min(extra_skills_ratio * 0.50, 0.15)

        # BONUS 2: Experiencia relevante (+20% máx)
        bonus_experience = 0.0
        if cv_analysis.experience_years:
            if cv_analysis.experience_years >= 10:
                bonus_experience = 0.20
            elif cv_analysis.experience_years >= 5:
                bonus_experience = 0.15
            elif cv_analysis.experience_years >= 3:
                bonus_experience = 0.10
            else:
                bonus_experience = cv_analysis.experience_years * 0.03

        # BONUS 3: High coverage (+10% si match >70% de skills)
        bonus_coverage = 0.10 if coverage_ratio >= 0.70 else 0.0

        # BONUS 4: Seniority match (detectar nivel)
        bonus_seniority = self._calculate_seniority_boost(cv_analysis, jd_analysis)

        # ==================================================================================
        # PASO 5: SCORE FINAL COMBINADO
        # ==================================================================================

        base_component = base_weighted_score * 0.70

        all_bonuses = bonus_extra_skills + bonus_experience + bonus_coverage + bonus_seniority
        bonus_component = min(all_bonuses, 0.30)

        final_score = min(base_component + bonus_component, 1.0)

        # ==================================================================================
        # LOGGING DETALLADO
        # ==================================================================================

        match_types_count = Counter([m['type'] for m in matched_skills.values()])

        logger.info("")
        logger.info("=" * 80)
        logger.info("SISTEMA V4.0 - FUZZY + TF-IDF + TAXONOMY MASIVA")
        logger.info("=" * 80)
        logger.info(f"ANALISIS AVANZADO DE HABILIDADES:")
        logger.info(f"   CV: {len(cv_skills)} skills | Vacante: {len(all_jd_skills)} skills")
        logger.info(f"   Required: {len(required_skills)} (peso 2x) | Preferred: {len(preferred_skills)} (peso 1x)")
        logger.info("")
        logger.info(f"TIPOS DE MATCH ENCONTRADOS:")
        logger.info(f"   Exactos (100%): {match_types_count.get('exact', 0)}")
        logger.info(f"   Substring (95%): {match_types_count.get('substring', 0)}")
        logger.info(f"   Fuzzy/Levenshtein (70-90%): {match_types_count.get('fuzzy', 0)}")
        logger.info(f"   Semanticos (65%): {match_types_count.get('semantic', 0)}")
        logger.info(f"   Total matched: {len(matched_skills)}/{len(all_jd_skills)} ({coverage_ratio:.1%} coverage)")
        logger.info("")
        logger.info(f"SCORES:")
        logger.info(f"   Base ponderado (TF-IDF): {base_weighted_score:.1%}")
        logger.info(f"   + Bonus skills extra: +{bonus_extra_skills:.1%}")
        logger.info(f"   + Bonus experiencia ({cv_analysis.experience_years} anios): +{bonus_experience:.1%}")
        logger.info(f"   + Bonus coverage: +{bonus_coverage:.1%}")
        logger.info(f"   + Bonus seniority: +{bonus_seniority:.1%}")
        logger.info("")
        logger.info(f"SCORE FINAL: {final_score:.1%}")

        return min(final_score, 1.0)

    def _find_semantic_matches(self, cv_skills: set, jd_skills: set) -> set:
        """
        Encuentra skills semánticamente relacionadas usando taxonomy UNIVERSAL para TODAS las industrias
        """
        semantic_matches = set()

        skill_groups = _get_universal_skill_taxonomy()

        # Buscar coincidencias en grupos semánticos
        for jd_skill in jd_skills:
            jd_skill_lower = jd_skill.lower()
            for group_name, group_skills in skill_groups.items():
                if any(keyword in jd_skill_lower for keyword in group_skills):
                    for cv_skill in cv_skills:
                        cv_skill_lower = cv_skill.lower()
                        if any(keyword in cv_skill_lower for keyword in group_skills):
                            semantic_matches.add(jd_skill)
                            break

        return semantic_matches

    def _is_semantic_match(self, jd_skill: str, cv_skills: List[str]) -> bool:
        """
        Verifica si una skill de la JD tiene match semántico con alguna skill del CV
        usando el taxonomy masivo de 800+ términos
        """
        skill_groups = _get_universal_skill_taxonomy()

        jd_lower = jd_skill.lower()

        for group_name, group_terms in skill_groups.items():
            if any(term in jd_lower for term in group_terms):
                for cv_skill in cv_skills:
                    cv_lower = cv_skill.lower()
                    if any(term in cv_lower for term in group_terms):
                        return True

        return False

    def _calculate_seniority_boost(self, cv_analysis: CVAnalysis, jd_analysis: JobDescription) -> float:
        """
        Calcula boost basado en match de nivel de seniority
        """
        seniority_levels = {
            'junior': ['junior', 'jr', 'entry', 'trainee', 'intern', 'becario', 'practicante', '0-2 years', '1 año'],
            'mid': ['mid', 'intermediate', 'profesional', '2-5 years', '3 años', '4 años'],
            'senior': ['senior', 'sr', 'lead', 'principal', 'expert', 'advanced', '5+ years', '7+ años', '10+ años'],
            'manager': ['manager', 'director', 'head', 'chief', 'gerente', 'jefe', 'líder'],
        }

        cv_text = (cv_analysis.summary or "").lower()
        cv_level = None
        for level, patterns in seniority_levels.items():
            if any(p in cv_text for p in patterns):
                cv_level = level
                break

        jd_text = (" ".join(jd_analysis.responsibilities) + " " + (jd_analysis.summary or "")).lower()
        jd_level = None
        for level, patterns in seniority_levels.items():
            if any(p in jd_text for p in patterns):
                jd_level = level
                break

        if cv_level and jd_level and cv_level == jd_level:
            return 0.05

        return 0.0

    async def _categorize_skills(self, skills: List[str]) -> dict:
        """
        Categoriza las skills DINÁMICAMENTE usando GPT según el perfil profesional
        """
        if not skills:
            return {}

        try:
            prompt = f"""
Organiza estas {len(skills)} habilidades en categorías LÓGICAS según el perfil profesional que detectes.

HABILIDADES:
{', '.join(skills[:80])}

INSTRUCCIONES:
1. Detecta el TIPO DE PERFIL (tecnología, salud, marketing, finanzas, diseño, etc.)
2. Crea 3-7 CATEGORÍAS RELEVANTES para ese perfil
3. Agrupa las habilidades en esas categorías
4. Si no sabes dónde clasificar algo, usa "Otros"

EJEMPLOS DE CATEGORÍAS SEGÚN PERFIL:

TECNOLOGÍA: "Lenguajes", "Frameworks", "Bases de Datos", "Cloud/DevOps", "Herramientas"
DISEÑO: "Diseño Gráfico", "UI/UX", "Video/Animación", "Herramientas Adobe", "Diseño Web"
MARKETING: "Marketing Digital", "SEO/SEM", "Redes Sociales", "Analytics", "Content Marketing"
MEDICINA: "Especialidades", "Procedimientos", "Equipos Médicos", "Sistemas Clínicos"
FINANZAS: "Análisis Financiero", "Auditoría", "Impuestos", "Software Contable"
INGENIERÍA: "Software CAD", "Gestión de Proyectos", "Normativas", "Especialidades"
VENTAS: "Técnicas de Venta", "CRM", "Prospección", "Negociación"

Responde SOLO en JSON (sin markdown):
{{
  "Categoría 1": ["skill1", "skill2"],
  "Categoría 2": ["skill3"]
}}
"""

            response = await self.openai_service.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "Eres experto en organizar habilidades de cualquier industria. Respondes SOLO en JSON. Siempre categoriza las mismas skills de la misma forma."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.0,
                seed=42,
                max_tokens=1500,
            )

            result = response.choices[0].message.content.strip()

            # Use robust JSON extraction
            from app.services.openai_service import _extract_json
            categories = _extract_json(result)

            logger.info(f"Skills categorizadas dinámicamente en {len(categories)} grupos")
            return categories

        except Exception as e:
            logger.warning(f"Error en categorización dinámica: {e}. Usando fallback.")
            return {"Habilidades": skills}

    def experience_match(
        self, cv_analysis: CVAnalysis, jd_analysis: JobDescription
    ) -> float:
        """
        Calcula coincidencia de experiencia con ENFOQUE HUMANO

        Returns:
            Score de experiencia (0 a 1)
        """
        try:
            logger.info(f"ANALISIS DE EXPERIENCIA:")
            logger.info(f"   CV experiencia: {cv_analysis.experience_years} anios")
            logger.info(f"   Vacante requiere: {jd_analysis.experience_required} anios")

            if (
                cv_analysis.experience_years is None
                or jd_analysis.experience_required is None
            ):
                logger.warning(f"   Datos faltantes - retornando 0.5 (neutral)")
                return 0.5

            cv_exp = cv_analysis.experience_years
            required_exp = jd_analysis.experience_required

            if cv_exp >= required_exp * 1.5:
                score = 1.0
                logger.info(f"   Tiene {cv_exp}/{required_exp} anios (150%+) = EXCELENTE -> {score:.0%}")
            elif cv_exp >= required_exp:
                score = 1.0
                logger.info(f"   Tiene {cv_exp}/{required_exp} anios (100%+) = PERFECTO -> {score:.0%}")
            elif cv_exp >= required_exp * 0.8:
                score = 0.9
                logger.info(f"   Tiene {cv_exp}/{required_exp} anios (80-99%) = MUY BUENO -> {score:.0%}")
            elif cv_exp >= required_exp * 0.6:
                score = 0.75
                logger.info(f"   Tiene {cv_exp}/{required_exp} anios (60-79%) = BUENO -> {score:.0%}")
            elif cv_exp >= required_exp * 0.4:
                score = 0.6
                logger.info(f"   Tiene {cv_exp}/{required_exp} anios (40-59%) = ACEPTABLE -> {score:.0%}")
            else:
                score = 0.4
                logger.info(f"   Tiene {cv_exp}/{required_exp} anios (<40%) = BAJO -> {score:.0%}")

            return score

        except Exception as e:
            logger.error(f"Error calculando experience match: {e}")
            import traceback
            logger.error(traceback.format_exc())
            raise

    async def match_cv_with_job(
        self,
        cv_text: Optional[str] = None,
        cv_file_bytes: Optional[bytes] = None,
        vacante_text: str = "",
    ) -> MatchResponse:
        """
        Realiza el análisis completo de afinidad entre CV y vacante

        Args:
            cv_text: Texto del CV (opcional)
            cv_file_bytes: Bytes del PDF del CV (opcional)
            vacante_text: Texto de la descripción de la vacante

        Returns:
            MatchResponse con el análisis completo
        """
        try:
            # 1. Obtener texto del CV
            if cv_file_bytes:
                cv_text = self.pdf_service.extract_text(cv_file_bytes)
            elif not cv_text:
                raise ValueError("Debe proporcionar cv_text o cv_file_bytes")

            # 2. Extraer y analizar imágenes del PDF (si es un PDF)
            skills_from_images = []
            if cv_file_bytes:
                logger.info("Extrayendo imágenes del PDF...")
                images_base64 = self.pdf_service.extract_images_from_pdf(cv_file_bytes, max_images=10)

                if images_base64:
                    logger.info(f"Se encontraron {len(images_base64)} imágenes en el PDF")
                    logger.info("Analizando imágenes con GPT-4 Vision para detectar tecnologías...")
                    skills_from_images = await self.openai_service.analyze_images_for_skills(images_base64)
                else:
                    logger.info("No se encontraron imágenes en el PDF")

            # 3. Analizar CV y vacante con GPT-3.5 IN PARALLEL
            logger.info("Analizando CV y vacante con OpenAI en paralelo...")

            # Check cache first
            cv_cache_key = _cache_key("cv", cv_text)
            jd_cache_key = _cache_key("jd", vacante_text)

            cached_cv = _cache_get(cv_cache_key)
            cached_jd = _cache_get(jd_cache_key)

            if cached_cv and cached_jd:
                cv_analysis = cached_cv
                jd_analysis = cached_jd
                logger.info("Using cached CV and JD analysis")
            elif cached_cv:
                cv_analysis = cached_cv
                jd_analysis = await self.openai_service.analyze_job_description(vacante_text)
                _cache_set(jd_cache_key, jd_analysis)
                logger.info("Using cached CV analysis, fresh JD analysis")
            elif cached_jd:
                cv_analysis = await self.openai_service.analyze_cv(cv_text)
                _cache_set(cv_cache_key, cv_analysis)
                jd_analysis = cached_jd
                logger.info("Fresh CV analysis, using cached JD analysis")
            else:
                # Parallelize CV + JD analysis
                cv_analysis, jd_analysis = await asyncio.gather(
                    self.openai_service.analyze_cv(cv_text),
                    self.openai_service.analyze_job_description(vacante_text),
                )
                _cache_set(cv_cache_key, cv_analysis)
                _cache_set(jd_cache_key, jd_analysis)

            logger.info(f"[MATCHING] CV analizado: {len(cv_analysis.skills)} skills del texto")
            logger.info(f"[MATCHING] Summary: {cv_analysis.summary[:100] if cv_analysis.summary else 'Sin resumen'}")

            # Combinar skills del texto con skills detectadas en imágenes
            if skills_from_images:
                logger.info(f"Agregando {len(skills_from_images)} tecnologías detectadas en imágenes al análisis")
                cv_analysis.skills.extend(skills_from_images)
                cv_analysis.skills = list(dict.fromkeys([s.lower() for s in cv_analysis.skills]))
                logger.info(f"Total de habilidades después del análisis visual: {len(cv_analysis.skills)}")

            # 3.5 NUEVO: Enriquecer con información de URLs (GitHub, Portfolio, etc.)
            if cv_analysis.github or cv_analysis.portfolio or cv_analysis.website:
                try:
                    logger.info("Enriqueciendo análisis con información de URLs...")
                    enriched_data = await self.url_enrichment_service.enrich_from_urls(cv_analysis)

                    if enriched_data['additional_skills']:
                        logger.info(f"Agregando {len(enriched_data['additional_skills'])} skills de URLs")
                        cv_analysis.skills.extend(enriched_data['additional_skills'])
                        cv_analysis.skills = list(dict.fromkeys([s.lower() for s in cv_analysis.skills]))
                        logger.info(f"Total después del enrichment: {len(cv_analysis.skills)} skills")

                    if enriched_data.get('github_stats'):
                        logger.info(f"GitHub: {enriched_data['github_stats'].get('public_repos', 0)} repos públicos")

                    if enriched_data.get('projects'):
                        logger.info(f"Proyectos detectados: {len(enriched_data['projects'])}")

                except Exception as e:
                    logger.warning(f"Error en enrichment (no crítico): {e}")

            # Categorizar skills automáticamente (async)
            cv_analysis.skills_by_category = await self._categorize_skills(cv_analysis.skills)

            # 4. Generar embeddings IN PARALLEL
            logger.info("Generando embeddings en paralelo...")
            cv_embedding, jd_embedding = await asyncio.gather(
                self.openai_service.generate_embedding(cv_text),
                self.openai_service.generate_embedding(vacante_text),
            )

            # 5. Calcular métricas
            logger.info("Calculando métricas de afinidad...")

            # Similitud semántica (embeddings)
            semantic_score = self.cosine_similarity(cv_embedding, jd_embedding)

            # Coincidencia de keywords (now async)
            keywords_score = await self.keywords_overlap(cv_analysis, jd_analysis)

            # Coincidencia de experiencia
            experience_score = self.experience_match(cv_analysis, jd_analysis)

            # 6. Calcular score final (promedio ponderado MÁS HUMANO)
            final_score = (
                (semantic_score * 0.45)
                + (keywords_score * 0.35)
                + (experience_score * 0.20)
            )

            # 7. Generar recomendaciones y resumen ejecutivo IN PARALLEL
            logger.info("Generando recomendaciones y resumen ejecutivo en paralelo...")
            recommendations, executive_summary = await asyncio.gather(
                self.openai_service.generate_recommendations(
                    cv_analysis, jd_analysis, final_score
                ),
                self.openai_service.generate_executive_summary(
                    cv_analysis, jd_analysis, final_score, keywords_score, semantic_score, experience_score
                ),
            )

            # 8. Preparar respuesta
            items = [
                MatchMethod(
                    metodo="semantic_similarity",
                    score=round(semantic_score, 3),
                    descripcion="Similitud semántica usando embeddings de OpenAI",
                ),
                MatchMethod(
                    metodo="keywords_overlap",
                    score=round(keywords_score, 3),
                    descripcion="Coincidencia de habilidades y palabras clave",
                ),
                MatchMethod(
                    metodo="experience_match",
                    score=round(experience_score, 3),
                    descripcion="Coincidencia de años de experiencia",
                ),
            ]

            # 8. Guardar COMPLETO en Supabase
            try:
                logger.info("Guardando datos extraídos del CV y vacante en Supabase...")
                save_result = await self._save_match_to_db(
                    cv_text=cv_text,
                    vacante_text=vacante_text,
                    score=final_score,
                    cv_embedding=cv_embedding,
                    jd_embedding=jd_embedding,
                    cv_analysis=cv_analysis,
                    jd_analysis=jd_analysis,
                    cv_file_bytes=cv_file_bytes,
                    items=items,
                )
                if save_result:
                    logger.info(f"Datos guardados: CV #{save_result['cv_id']}, Vacante #{save_result['vacante_id']}, Match #{save_result['match_id']}")
                else:
                    logger.warning("No se pudieron guardar todos los datos en BD")
            except Exception as e:
                logger.warning(f"Error guardando en BD (no afecta resultado): {e}")

            return MatchResponse(
                score_final=round(final_score, 3),
                items=items,
                recomendaciones=recommendations,
                executive_summary=executive_summary,
                candidate_info=cv_analysis,
                timestamp=datetime.utcnow().isoformat(),
            )

        except Exception as e:
            logger.error(f"Error en match_cv_with_job: {e}")
            raise

    async def _save_match_to_db(
        self,
        cv_text: str,
        vacante_text: str,
        score: float,
        cv_embedding: List[float],
        jd_embedding: List[float],
        cv_analysis: CVAnalysis = None,
        jd_analysis: JobDescription = None,
        cv_file_bytes: bytes = None,
        items: List[MatchMethod] = None,
    ):
        """
        Guarda el CV, vacante y resultado del match en Supabase
        """
        try:
            logger.info("Guardando datos extraídos en Supabase (BD solamente, sin archivo PDF)...")
            cv_id = None
            vacante_id = None

            # 1. GUARDAR CV EN TABLA talentmatcher_cvs
            try:
                cv_data = {
                    "text_content": cv_text,
                    "embedding": cv_embedding,
                    "filename": None,
                    "file_path": None,
                    "summary": cv_analysis.summary if cv_analysis else "",
                }

                if cv_analysis:
                    cv_data["name"] = cv_analysis.name
                    cv_data["email"] = cv_analysis.email
                    cv_data["phone"] = cv_analysis.phone
                    cv_data["location"] = cv_analysis.location

                    cv_data["linkedin"] = cv_analysis.linkedin
                    cv_data["github"] = cv_analysis.github
                    cv_data["portfolio"] = cv_analysis.portfolio
                    cv_data["website"] = cv_analysis.website

                    cv_data["skills"] = cv_analysis.skills
                    cv_data["skills_by_category"] = cv_analysis.skills_by_category
                    cv_data["experience_years"] = cv_analysis.experience_years
                    cv_data["experience_details"] = cv_analysis.experience_details

                    cv_data["education"] = cv_analysis.education
                    cv_data["languages"] = cv_analysis.languages
                    cv_data["certifications"] = cv_analysis.certifications

                cv_result = self.supabase.table("talentmatcher_cvs").insert(cv_data).execute()
                cv_id = cv_result.data[0]["id"]
                logger.info(f"CV guardado en BD con ID: {cv_id} - {cv_analysis.name if cv_analysis and cv_analysis.name else 'Sin nombre'}")
            except Exception as cv_error:
                logger.warning(f"No se pudo guardar CV en BD: {cv_error}")

            # 3. GUARDAR VACANTE EN TABLA talentmatcher_vacantes
            try:
                vacante_data = {
                    "description": vacante_text,
                    "embedding": jd_embedding,
                    "title": f"Vacante - {datetime.utcnow().strftime('%Y-%m-%d %H:%M')}",
                    "summary": jd_analysis.summary if jd_analysis else "",
                }

                if jd_analysis:
                    vacante_data["required_skills"] = jd_analysis.required_skills
                    vacante_data["preferred_skills"] = jd_analysis.preferred_skills
                    vacante_data["experience_required"] = jd_analysis.experience_required
                    vacante_data["education_required"] = jd_analysis.education_required
                    vacante_data["responsibilities"] = jd_analysis.responsibilities

                vacante_result = self.supabase.table("talentmatcher_vacantes").insert(vacante_data).execute()
                vacante_id = vacante_result.data[0]["id"]
                logger.info(f"Vacante guardada en BD con ID: {vacante_id}")
            except Exception as vacante_error:
                logger.warning(f"No se pudo guardar vacante en BD: {vacante_error}")

            # 4. GUARDAR MATCH EN TABLA talentmatcher_matches
            try:
                match_data = {
                    "cv_id": cv_id,
                    "vacante_id": vacante_id,
                    "score": score,
                    "cv_embedding": cv_embedding,
                    "jd_embedding": jd_embedding,
                }

                if items:
                    for item in items:
                        if item.metodo == "semantic_similarity":
                            match_data["semantic_score"] = item.score
                        elif item.metodo == "keywords_overlap":
                            match_data["keywords_score"] = item.score
                        elif item.metodo == "experience_match":
                            match_data["experience_score"] = item.score

                    match_data["metadata"] = {
                        "items": [
                            {
                                "metodo": item.metodo,
                                "score": item.score,
                                "descripcion": item.descripcion
                            }
                            for item in items
                        ],
                        "candidate_info": {
                            "name": cv_analysis.name if cv_analysis else None,
                            "email": cv_analysis.email if cv_analysis else None,
                            "skills_count": len(cv_analysis.skills) if cv_analysis else 0,
                            "experience_years": cv_analysis.experience_years if cv_analysis else None,
                        } if cv_analysis else None,
                        "timestamp": datetime.utcnow().isoformat()
                    }

                match_result = self.supabase.table("talentmatcher_matches").insert(match_data).execute()
                match_id = match_result.data[0]["id"]
                logger.info(f"Match guardado en BD con ID: {match_id}")
                logger.info(f"Datos completos guardados: CV #{cv_id}, Vacante #{vacante_id}, Match #{match_id}")

                return {
                    "cv_id": cv_id,
                    "vacante_id": vacante_id,
                    "match_id": match_id
                }

            except Exception as match_error:
                logger.warning(f"No se pudo guardar match en BD: {match_error}")
                return None

        except Exception as e:
            logger.error(f"Error general guardando en BD: {e}")
            import traceback
            logger.error(traceback.format_exc())
            return None
