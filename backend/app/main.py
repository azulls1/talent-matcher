"""
Aplicación principal FastAPI
"""
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from app.api.endpoints import router
from app.core.config import settings
from app.core.security import SecurityFilter
import logging

# Configurar logging (solo errores en producción)
log_level = logging.ERROR if settings.ENVIRONMENT == "production" else logging.WARNING
logging.basicConfig(
    level=log_level,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

logger = logging.getLogger(__name__)

# Agregar filtro de seguridad a todos los handlers
for handler in logging.root.handlers:
    handler.addFilter(SecurityFilter())

# Configurar rate limiter
limiter = Limiter(key_func=get_remote_address, default_limits=[settings.RATE_LIMIT])


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan context manager para startup y shutdown"""
    # Startup
    if settings.ENVIRONMENT != "production":
        logger.warning("API iniciada en modo: %s", settings.ENVIRONMENT)
    yield
    # Shutdown
    pass


# Crear aplicación FastAPI
app = FastAPI(
    title="IAgentek Talent Matcher API",
    description="API para análisis de afinidad entre CVs y vacantes usando IA",
    version="1.0.0",
    docs_url=None if settings.ENVIRONMENT == "production" else "/docs",
    redoc_url=None if settings.ENVIRONMENT == "production" else "/redoc",
    lifespan=lifespan,
)

# Configurar rate limiter en la app
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins_list,
    allow_credentials=True,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization", "X-API-Key", "Accept"],
)


@app.middleware("http")
async def add_security_headers(request: Request, call_next):
    """Middleware para agregar headers de seguridad a todas las respuestas"""
    response: Response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Strict-Transport-Security"] = "max-age=63072000; includeSubDomains; preload"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    response.headers["Permissions-Policy"] = "geolocation=(), camera=(), microphone=()"
    return response


# Incluir rutas
app.include_router(router, prefix="", tags=["matching"])


# Endpoint raíz
@app.get("/")
async def root():
    """Endpoint raíz de la API"""
    return {
        "message": "IAgentek Talent Matcher API",
        "version": "1.0.0",
        "status": "running",
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=settings.PORT,
        reload=settings.ENVIRONMENT == "development",
    )
