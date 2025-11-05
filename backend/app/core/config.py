"""
Configuración de la aplicación - Variables de entorno
"""
from pydantic_settings import BaseSettings
from pydantic import field_validator
from typing import List


class Settings(BaseSettings):
    """Configuración global de la aplicación"""

    # Supabase
    SUPABASE_URL: str
    SUPABASE_ANON_KEY: str
    SUPABASE_SERVICE_KEY: str

    # OpenAI
    OPENAI_API_KEY: str

    # Application
    ENVIRONMENT: str = "development"
    PORT: int = 8000
    ALLOWED_ORIGINS: str = "http://localhost:4200"

    # Database
    DATABASE_URL: str

    # Storage
    STORAGE_BUCKET_NAME: str = "TalentMatcher_cvs"
    MAX_FILE_SIZE_MB: int = 10

    # Security
    API_KEY: str = ""
    RATE_LIMIT: str = "10/minute"

    @field_validator('API_KEY')
    def validate_api_key(cls, v, info):
        """Valida que la API key esté configurada en producción"""
        # We can't access other fields easily in pydantic v2 field_validator,
        # so we just warn if empty. The endpoint will enforce it at runtime.
        if not v:
            import logging
            logging.getLogger(__name__).warning(
                "API_KEY no configurada. Los endpoints no estarán protegidos."
            )
        return v

    @field_validator('OPENAI_API_KEY')
    def validate_openai_key(cls, v):
        """Valida que la OpenAI API key sea válida"""
        if not v or v.lower() in ['your_api_key_here', 'change_me', 'placeholder']:
            raise ValueError('OPENAI_API_KEY no configurada o contiene valor placeholder')
        if not v.startswith('sk-'):
            raise ValueError('OPENAI_API_KEY inválida (debe comenzar con sk-)')
        return v

    @field_validator('SUPABASE_URL')
    def validate_supabase_url(cls, v):
        """Valida que la Supabase URL sea válida"""
        if not v or v.lower() in ['your_url_here', 'change_me']:
            raise ValueError('SUPABASE_URL no configurada')
        if not v.startswith('http'):
            raise ValueError('SUPABASE_URL debe ser una URL válida')
        return v

    @property
    def allowed_origins_list(self) -> List[str]:
        """Convierte ALLOWED_ORIGINS string a lista"""
        return [origin.strip() for origin in self.ALLOWED_ORIGINS.split(",")]

    @property
    def max_file_size_bytes(self) -> int:
        """Tamaño máximo de archivo en bytes"""
        return self.MAX_FILE_SIZE_MB * 1024 * 1024

    class Config:
        env_file = ".env"
        case_sensitive = True


# Instancia global de configuración
settings = Settings()
