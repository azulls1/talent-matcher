"""
Endpoints de la API FastAPI
"""
from fastapi import APIRouter, UploadFile, File, Form, HTTPException, Request, Depends, Security
from fastapi.security import APIKeyHeader
from slowapi import Limiter
from slowapi.util import get_remote_address
from app.models.schemas import HealthResponse, MatchResponse
from app.services.matching_service import MatchingService
from app.core.config import settings
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

router = APIRouter()

# Rate limiter (shares state with the one in main.py via app.state)
limiter = Limiter(key_func=get_remote_address)

# API Key security scheme
api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)


async def verify_api_key(api_key: str = Security(api_key_header)):
    """
    Verifica que el header X-API-Key contenga una API key válida.
    Si API_KEY no está configurada en settings, se omite la verificación.
    """
    if settings.API_KEY:
        if not api_key or api_key != settings.API_KEY:
            raise HTTPException(
                status_code=403,
                detail="API key inválida o no proporcionada",
            )
    return api_key


@router.get("/health", response_model=HealthResponse)
async def health_check():
    """
    Endpoint de salud para verificar que el servicio está operativo

    Returns:
        HealthResponse con estado del servicio
    """
    return HealthResponse(
        status="ok", environment=settings.ENVIRONMENT, timestamp=datetime.utcnow().isoformat()
    )


@router.post("/match", response_model=MatchResponse)
@limiter.limit(settings.RATE_LIMIT)
async def match_cv_with_job(
    request: Request,
    vacante_text: str = Form(..., description="Descripción de la vacante (requerido)"),
    cv_file: UploadFile = File(None, description="Archivo PDF del CV (opcional)"),
    cv_text: str = Form(None, description="Texto del CV (opcional)"),
    _api_key: str = Depends(verify_api_key),
):
    """
    Analiza la afinidad entre un CV y una descripción de vacante

    Args:
        request: Request object (required by slowapi rate limiter)
        vacante_text: Descripción completa de la vacante (requerido)
        cv_file: Archivo PDF del CV (opcional)
        cv_text: Texto del CV como alternativa al archivo (opcional)

    Returns:
        MatchResponse con score de afinidad, detalle de métodos y recomendaciones

    Raises:
        HTTPException 400: Si no se proporciona CV o vacante
        HTTPException 413: Si el archivo es muy grande
        HTTPException 415: Si el archivo no es PDF
        HTTPException 500: Error interno del servidor
    """
    try:
        # Validar que se proporcionó un CV (archivo o texto)
        if not cv_file and not cv_text:
            raise HTTPException(
                status_code=400,
                detail="Debe proporcionar cv_file (PDF) o cv_text",
            )

        # Validar que se proporcionó descripción de vacante
        if not vacante_text or not vacante_text.strip():
            raise HTTPException(
                status_code=400,
                detail="Debe proporcionar vacante_text",
            )

        # Validar longitud de vacante_text
        if len(vacante_text) > 10000:
            raise HTTPException(
                status_code=400,
                detail="vacante_text excede el límite de 10,000 caracteres",
            )

        # Validar longitud de cv_text
        if cv_text and len(cv_text) > 20000:
            raise HTTPException(
                status_code=400,
                detail="cv_text excede el límite de 20,000 caracteres",
            )

        cv_file_bytes = None

        # Si se proporcionó archivo, validar y leer
        if cv_file:
            # Validar tipo de archivo por content_type
            if cv_file.content_type != "application/pdf":
                raise HTTPException(
                    status_code=415,
                    detail="Tipo de archivo no soportado. Solo se acepta PDF.",
                )

            # Leer el contenido completo del archivo
            cv_file_bytes = await cv_file.read()

            # Verificar tamaño del archivo
            if len(cv_file_bytes) > settings.max_file_size_bytes:
                raise HTTPException(
                    status_code=413,
                    detail=f"Archivo muy grande. Máximo: {settings.MAX_FILE_SIZE_MB}MB",
                )

            # Validar magic bytes de PDF
            if not cv_file_bytes[:4] == b'%PDF':
                raise HTTPException(
                    status_code=415,
                    detail="El archivo no es un PDF válido (magic bytes inválidos).",
                )

        # Crear servicio de matching
        matching_service = MatchingService()

        # Realizar análisis
        result = await matching_service.match_cv_with_job(
            cv_text=cv_text if cv_text else None,
            cv_file_bytes=cv_file_bytes if cv_file_bytes else None,
            vacante_text=vacante_text,
        )

        return result

    except HTTPException:
        # Re-lanzar excepciones HTTP
        raise
    except Exception as e:
        logger.error("Error en análisis", exc_info=False)
        raise HTTPException(
            status_code=500,
            detail="Error procesando solicitud",
        )
