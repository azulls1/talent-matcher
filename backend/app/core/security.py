"""
Módulo de seguridad para proteger información sensible
"""
import re
from typing import Any, Dict
import logging

logger = logging.getLogger(__name__)


class SecurityFilter(logging.Filter):
    """
    Filtro de logging para sanitizar información sensible
    """
    
    SENSITIVE_PATTERNS = [
        # API Keys
        (r'sk-[a-zA-Z0-9\-_]{20,}', '[API_KEY_REDACTED]'),
        (r'Bearer\s+[a-zA-Z0-9\-_\.]+', 'Bearer [TOKEN_REDACTED]'),

        # URLs con credenciales (must come before email pattern to avoid
        # the email regex matching the password@host portion of URLs)
        (r'://[^:]+:[^@]+@', '://[USER]:[PASS]@'),

        # Emails
        (r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', '[EMAIL_REDACTED]'),

        # Teléfonos
        (r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b', '[PHONE_REDACTED]'),
        (r'\(\d{3}\)\s*\d{3}[-.]?\d{4}', '[PHONE_REDACTED]'),

        # Tokens JWT
        (r'eyJ[a-zA-Z0-9\-_]+\.eyJ[a-zA-Z0-9\-_]+\.[a-zA-Z0-9\-_]+', '[JWT_REDACTED]'),

        # Claves privadas
        (r'-----BEGIN [A-Z ]+-----[\s\S]+-----END [A-Z ]+-----', '[PRIVATE_KEY_REDACTED]'),
    ]
    
    def filter(self, record):
        """
        Sanitiza el mensaje de log antes de ser emitido
        """
        if hasattr(record, 'msg') and isinstance(record.msg, str):
            for pattern, replacement in self.SENSITIVE_PATTERNS:
                record.msg = re.sub(pattern, replacement, record.msg)
        return True


def sanitize_dict(data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Sanitiza un diccionario removiendo/ocultando información sensible
    
    Args:
        data: Diccionario a sanitizar
        
    Returns:
        Diccionario sanitizado
    """
    SENSITIVE_KEYS = {
        'password', 'passwd', 'pwd',
        'secret', 'api_key', 'apikey', 'token',
        'authorization', 'auth',
        'credit_card', 'card_number',
        'ssn', 'social_security',
        'key', 'private_key', 'public_key',
        'openai_api_key', 'supabase_key',
    }
    
    if not isinstance(data, dict):
        return data
    
    sanitized = {}
    for key, value in data.items():
        key_lower = key.lower()
        
        # Si la clave es sensible, ocultar el valor
        if any(sensitive in key_lower for sensitive in SENSITIVE_KEYS):
            if value and len(str(value)) > 4:
                sanitized[key] = f"{str(value)[:4]}...{'*' * 8}"
            else:
                sanitized[key] = "[REDACTED]"
        # Si el valor es un diccionario, sanitizar recursivamente
        elif isinstance(value, dict):
            sanitized[key] = sanitize_dict(value)
        # Si el valor es una lista, sanitizar cada elemento
        elif isinstance(value, list):
            sanitized[key] = [
                sanitize_dict(item) if isinstance(item, dict) else item
                for item in value
            ]
        else:
            sanitized[key] = value
    
    return sanitized


def mask_string(text: str, visible_chars: int = 4) -> str:
    """
    Enmascara un string mostrando solo los primeros caracteres
    
    Args:
        text: String a enmascarar
        visible_chars: Número de caracteres visibles al inicio
        
    Returns:
        String enmascarado
    """
    if not text or len(text) <= visible_chars:
        return "[REDACTED]"
    
    return f"{text[:visible_chars]}...{'*' * 8}"


def is_production() -> bool:
    """
    Verifica si el entorno es producción
    
    Returns:
        True si es producción, False en caso contrario
    """
    from app.core.config import settings
    return settings.ENVIRONMENT == "production"


def get_safe_error_message(error: Exception) -> str:
    """
    Obtiene un mensaje de error seguro sin exponer detalles internos
    
    Args:
        error: Excepción capturada
        
    Returns:
        Mensaje de error seguro
    """
    if is_production():
        # En producción, no exponer detalles internos
        return "Error procesando solicitud"
    else:
        # En desarrollo, mostrar más detalles (pero sin datos sensibles)
        return str(error)[:200]  # Limitar longitud


def validate_api_key(api_key: str, key_name: str = "API Key") -> None:
    """
    Valida que una API key no esté vacía o sea un placeholder
    
    Args:
        api_key: API key a validar
        key_name: Nombre de la clave para el mensaje de error
        
    Raises:
        ValueError: Si la API key es inválida
    """
    if not api_key:
        raise ValueError(f"{key_name} no configurada")
    
    # Validar que no sea un placeholder común
    invalid_values = [
        'your_api_key_here',
        'your-api-key',
        'api_key_here',
        'change_me',
        'placeholder',
        'xxx',
        'yyy',
    ]
    
    if api_key.lower() in invalid_values:
        raise ValueError(f"{key_name} contiene un valor placeholder. Configure una clave válida.")

