"""
Cliente de Supabase para interactuar con la base de datos y storage
"""
from supabase import create_client, Client
from app.core.config import settings
import logging

logger = logging.getLogger(__name__)


class SupabaseClient:
    """Cliente singleton para Supabase"""

    _instance: Client = None

    @classmethod
    def get_client(cls) -> Client:
        """Obtiene o crea la instancia del cliente de Supabase"""
        if cls._instance is None:
            try:
                cls._instance = create_client(
                    settings.SUPABASE_URL, settings.SUPABASE_SERVICE_KEY
                )
                logger.info("Cliente de Supabase inicializado correctamente")
            except Exception as e:
                logger.error(f"Error al inicializar cliente de Supabase: {e}")
                raise

        return cls._instance


# Función helper para obtener el cliente
def get_supabase_client() -> Client:
    """Obtiene el cliente de Supabase"""
    return SupabaseClient.get_client()

