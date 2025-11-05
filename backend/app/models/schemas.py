"""
Modelos Pydantic para validación de datos
"""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class HealthResponse(BaseModel):
    """Respuesta del endpoint de salud"""

    status: str = "ok"
    environment: str
    timestamp: str


class MatchMethod(BaseModel):
    """Detalle de un método de matching"""

    metodo: str
    score: float = Field(..., ge=0.0, le=1.0)
    descripcion: Optional[str] = None


class MatchResponse(BaseModel):
    """Respuesta del análisis de afinidad"""

    score_final: float = Field(..., ge=0.0, le=1.0)
    items: List[MatchMethod]
    recomendaciones: List[str]
    executive_summary: Optional[str] = None  # Resumen ejecutivo generado por IA sobre el match
    candidate_info: Optional["CVAnalysis"] = None  # Información del candidato
    cv_id: Optional[str] = None
    vacante_id: Optional[str] = None
    timestamp: str


class CVAnalysis(BaseModel):
    """Análisis estructurado de un CV"""

    # Información de contacto
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    location: Optional[str] = None
    linkedin: Optional[str] = None
    github: Optional[str] = None
    portfolio: Optional[str] = None
    website: Optional[str] = None
    
    # Habilidades y experiencia
    skills: List[str] = Field(default_factory=list)
    experience_years: Optional[int] = None
    experience_details: List[str] = Field(default_factory=list)  # Descripción de experiencia
    
    # Educación y certificaciones
    education: List[str] = Field(default_factory=list)
    languages: List[str] = Field(default_factory=list)
    certifications: List[str] = Field(default_factory=list)
    
    # Resumen
    summary: str = ""
    
    # Categorización de skills (nuevo)
    skills_by_category: Optional[dict] = None


class JobDescription(BaseModel):
    """Análisis estructurado de una vacante"""

    required_skills: List[str] = Field(default_factory=list)
    preferred_skills: Optional[List[str]] = Field(default=None)  # Acepta None y lo convierte a []
    experience_required: Optional[int] = None
    education_required: List[str] = Field(default_factory=list)
    responsibilities: List[str] = Field(default_factory=list)
    summary: str = ""
    
    def __init__(self, **data):
        # Convertir None a [] para preferred_skills
        if data.get('preferred_skills') is None:
            data['preferred_skills'] = []
        super().__init__(**data)

