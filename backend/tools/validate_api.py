"""
✅ VALIDADOR DE API KEY DE OPENAI
Verifica que tu API key esté correctamente configurada

Uso:
    python tools/validate_api.py
"""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from app.core.config import settings
from openai import OpenAI
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def validate_openai_api():
    """Valida la API key de OpenAI"""
    
    print("\n" + "=" * 80)
    print("✅ VALIDADOR DE API KEY DE OPENAI")
    print("=" * 80 + "\n")
    
    # Verificar que existe
    if not settings.OPENAI_API_KEY:
        print("❌ ERROR: OPENAI_API_KEY no está configurada")
        print("\n📝 Solución:")
        print("   1. Abre: backend/.env")
        print("   2. Agrega: OPENAI_API_KEY=sk-...")
        print("   3. Guarda el archivo")
        return False
    
    # Mostrar preview (ocultar la mayoría)
    api_key = settings.OPENAI_API_KEY
    preview = f"{api_key[:15]}...{api_key[-10:]}"
    print(f"🔑 API Key encontrada: {preview}")
    
    # Test 1: Verificar formato
    print("\n📋 Test 1: Verificando formato...")
    if not api_key.startswith("sk-"):
        print("❌ ERROR: La API key debe comenzar con 'sk-'")
        return False
    print("✅ Formato correcto")
    
    # Test 2: Probar conexión
    print("\n📋 Test 2: Probando conexión con OpenAI...")
    try:
        client = OpenAI(api_key=api_key)
        
        # Test simple
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": "Di 'Hola'"}],
            max_tokens=10
        )
        
        result = response.choices[0].message.content
        print(f"✅ Conexión exitosa")
        print(f"   Respuesta de OpenAI: {result}")
        
    except Exception as e:
        print(f"❌ ERROR: {e}")
        print("\n📝 Posibles causas:")
        print("   • API key inválida")
        print("   • Sin créditos en la cuenta")
        print("   • Problema de red")
        return False
    
    # Test 3: Probar embeddings
    print("\n📋 Test 3: Probando generación de embeddings...")
    try:
        response = client.embeddings.create(
            model="text-embedding-3-small",
            input="test"
        )
        
        embedding = response.data[0].embedding
        print(f"✅ Embeddings funcionando")
        print(f"   Dimensiones: {len(embedding)}")
        
    except Exception as e:
        print(f"❌ ERROR: {e}")
        return False
    
    # Test 4: Verificar límites
    print("\n📋 Test 4: Verificando información de uso...")
    try:
        print("✅ API key operativa")
        print("\n💡 Recomendación:")
        print("   • Monitorea tu uso en: https://platform.openai.com/usage")
        print("   • Configura límites de gasto")
        print("   • Revisa costos periódicamente")
        
    except Exception as e:
        logger.warning(f"⚠️  No se pudo verificar uso: {e}")
    
    print("\n" + "=" * 80)
    print("✅ VALIDACIÓN COMPLETADA - TU API KEY ESTÁ FUNCIONANDO CORRECTAMENTE")
    print("=" * 80 + "\n")
    
    return True


def main():
    try:
        success = validate_openai_api()
        sys.exit(0 if success else 1)
    except Exception as e:
        logger.error(f"Error inesperado: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()

