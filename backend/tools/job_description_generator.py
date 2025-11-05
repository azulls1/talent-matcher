"""
📝 GENERADOR DE DESCRIPCIONES DE VACANTES PROFESIONALES
Crea descripciones completas desde una idea simple

Uso:
    python tools/job_description_generator.py "Desarrollador Python senior para fintech"
    python tools/job_description_generator.py --input idea.txt --output vacante.txt
"""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from app.services.openai_service import OpenAIService
import argparse
import logging
import json

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def generate_job_description(idea: str, output_file: str = None):
    """
    Genera una descripción de vacante profesional

    Args:
        idea: Idea simple de la vacante
        output_file: Archivo de salida (opcional)
    """
    openai_service = OpenAIService()
    
    logger.info("📝 Generando descripción de vacante...")
    
    prompt = f"""
Genera una descripción de vacante profesional y completa basada en esta idea:

"{idea}"

Genera un JSON con esta estructura:
{{
    "titulo": "Título profesional del puesto",
    "resumen": "Resumen ejecutivo atractivo (2-3 líneas)",
    "sobre_nosotros": "Descripción breve de la empresa ficticia (o adaptar si se menciona)",
    "responsabilidades": [
        "Responsabilidad 1",
        "Responsabilidad 2",
        "etc (5-7 items)"
    ],
    "requisitos_obligatorios": [
        "Requisito 1",
        "Requisito 2",
        "etc (5-8 items)"
    ],
    "requisitos_deseables": [
        "Deseable 1",
        "Deseable 2",
        "etc (3-5 items)"
    ],
    "habilidades_tecnicas": [
        "Skill 1",
        "Skill 2",
        "etc (8-12 items)"
    ],
    "habilidades_blandas": [
        "Soft skill 1",
        "Soft skill 2",
        "etc (4-6 items)"
    ],
    "beneficios": [
        "Beneficio 1",
        "Beneficio 2",
        "etc (5-7 items)"
    ],
    "modalidad": "Remoto / Híbrido / Presencial",
    "ubicacion": "Ubicación aproximada",
    "rango_salarial": "Rango competitivo estimado",
    "tipo_contrato": "Tiempo completo / etc",
    "experiencia_requerida": "X años"
}}

Haz la vacante atractiva, profesional y realista.
Responde SOLO con el JSON.
"""
    
    response = openai_service.client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {
                "role": "system",
                "content": "Eres un experto en reclutamiento que crea descripciones de vacantes profesionales y atractivas."
            },
            {"role": "user", "content": prompt}
        ],
        temperature=0.7,
        max_tokens=2000
    )
    
    result = response.choices[0].message.content.strip()
    
    # Limpiar markdown
    if result.startswith("```json"):
        result = result[7:]
    if result.endswith("```"):
        result = result[:-3]
    
    data = json.loads(result.strip())
    
    # Formatear salida
    output = []
    output.append("═" * 80)
    output.append(data['titulo'].upper())
    output.append("═" * 80)
    output.append("")
    output.append(data['resumen'])
    output.append("")
    
    output.append("─" * 80)
    output.append("📍 DETALLES DE LA POSICIÓN")
    output.append("─" * 80)
    output.append(f"• Modalidad: {data['modalidad']}")
    output.append(f"• Ubicación: {data['ubicacion']}")
    output.append(f"• Tipo de contrato: {data['tipo_contrato']}")
    output.append(f"• Experiencia requerida: {data['experiencia_requerida']}")
    output.append(f"• Rango salarial: {data['rango_salarial']}")
    output.append("")
    
    output.append("─" * 80)
    output.append("🏢 SOBRE NOSOTROS")
    output.append("─" * 80)
    output.append(data['sobre_nosotros'])
    output.append("")
    
    output.append("─" * 80)
    output.append("💼 RESPONSABILIDADES")
    output.append("─" * 80)
    for item in data['responsabilidades']:
        output.append(f"• {item}")
    output.append("")
    
    output.append("─" * 80)
    output.append("✅ REQUISITOS OBLIGATORIOS")
    output.append("─" * 80)
    for item in data['requisitos_obligatorios']:
        output.append(f"• {item}")
    output.append("")
    
    output.append("─" * 80)
    output.append("⭐ REQUISITOS DESEABLES")
    output.append("─" * 80)
    for item in data['requisitos_deseables']:
        output.append(f"• {item}")
    output.append("")
    
    output.append("─" * 80)
    output.append("🔧 HABILIDADES TÉCNICAS")
    output.append("─" * 80)
    for item in data['habilidades_tecnicas']:
        output.append(f"• {item}")
    output.append("")
    
    output.append("─" * 80)
    output.append("🤝 HABILIDADES BLANDAS")
    output.append("─" * 80)
    for item in data['habilidades_blandas']:
        output.append(f"• {item}")
    output.append("")
    
    output.append("─" * 80)
    output.append("🎁 BENEFICIOS")
    output.append("─" * 80)
    for item in data['beneficios']:
        output.append(f"• {item}")
    output.append("")
    
    output.append("═" * 80)
    output.append("📧 CÓMO APLICAR")
    output.append("═" * 80)
    output.append("Envía tu CV y carta de presentación a: reclutamiento@iagentek.com")
    output.append("")
    output.append("═" * 80)
    
    description = '\n'.join(output)
    
    # Mostrar
    print(description)
    
    # Guardar si se especificó
    if output_file:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(description)
        logger.info(f"\n📁 Vacante guardada en: {output_file}")
    
    return description


def main():
    parser = argparse.ArgumentParser(
        description='📝 Generador de Vacantes - IAgentek'
    )
    
    parser.add_argument(
        'idea',
        nargs='?',
        type=str,
        help='Idea de la vacante (ej: "Desarrollador Python senior")'
    )
    
    parser.add_argument(
        '--input',
        type=str,
        help='Archivo con la idea de la vacante'
    )
    
    parser.add_argument(
        '--output',
        type=str,
        default=None,
        help='Archivo de salida (opcional)'
    )
    
    args = parser.parse_args()
    
    # Obtener idea
    if args.input:
        with open(args.input, 'r', encoding='utf-8') as f:
            idea = f.read()
    elif args.idea:
        idea = args.idea
    else:
        logger.error("❌ Debes proporcionar una idea (texto o --input)")
        sys.exit(1)
    
    # Generar
    generate_job_description(idea, args.output)


if __name__ == "__main__":
    main()

