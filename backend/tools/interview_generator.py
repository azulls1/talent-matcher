"""
💬 GENERADOR DE PREGUNTAS DE ENTREVISTA
Crea preguntas personalizadas basadas en el CV y la vacante

Uso:
    python tools/interview_generator.py --cv cv.pdf --vacante vacante.txt --output preguntas.txt
    python tools/interview_generator.py --cv-text "texto del CV" --vacante vacante.txt
"""
import sys
import os
import asyncio
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from app.services.openai_service import OpenAIService
from app.services.pdf_service import PDFService
import argparse
import logging
import json

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


async def generate_interview_questions(cv_text: str, vacante_text: str, output_file: str):
    """
    Genera preguntas de entrevista personalizadas

    Args:
        cv_text: Texto del CV
        vacante_text: Texto de la vacante
        output_file: Archivo de salida
    """
    openai_service = OpenAIService()
    
    logger.info("🤖 Analizando CV...")
    cv_analysis = openai_service.analyze_cv(cv_text)
    
    logger.info("📋 Analizando vacante...")
    jd_analysis = openai_service.analyze_job_description(vacante_text)
    
    logger.info("💬 Generando preguntas de entrevista...")
    
    # Prompt para generar preguntas
    prompt = f"""
Genera preguntas de entrevista personalizadas basadas en este CV y vacante.

CV DEL CANDIDATO:
- Skills: {', '.join(cv_analysis.skills[:15])}
- Experiencia: {cv_analysis.experience_years} años
- Educación: {', '.join(cv_analysis.education)}
- Resumen: {cv_analysis.summary}

VACANTE:
- Skills requeridas: {', '.join(jd_analysis.required_skills[:15])}
- Experiencia requerida: {jd_analysis.experience_required} años
- Responsabilidades: {', '.join(jd_analysis.responsibilities[:5])}

Genera preguntas en formato JSON:
{{
    "tecnicas": [
        {{
            "pregunta": "pregunta técnica específica",
            "objetivo": "qué evalúa esta pregunta",
            "respuesta_esperada": "tipo de respuesta que buscas"
        }}
    ],
    "experiencia": [
        {{
            "pregunta": "pregunta sobre experiencia",
            "objetivo": "qué evalúa",
            "respuesta_esperada": "tipo de respuesta"
        }}
    ],
    "situacionales": [
        {{
            "pregunta": "pregunta situacional",
            "objetivo": "qué evalúa",
            "respuesta_esperada": "tipo de respuesta"
        }}
    ],
    "cultura": [
        {{
            "pregunta": "pregunta sobre fit cultural",
            "objetivo": "qué evalúa",
            "respuesta_esperada": "tipo de respuesta"
        }}
    ]
}}

Genera:
- 5 preguntas técnicas (específicas a las skills del CV y vacante)
- 3 preguntas de experiencia (sobre proyectos o roles previos)
- 2 preguntas situacionales (manejo de situaciones)
- 2 preguntas de cultura fit

Responde SOLO con el JSON.
"""
    
    response = openai_service.client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {
                "role": "system",
                "content": "Eres un experto en reclutamiento y entrevistas técnicas. Generas preguntas específicas y relevantes."
            },
            {"role": "user", "content": prompt}
        ],
        temperature=0.7,
        max_tokens=2000
    )
    
    result = response.choices[0].message.content.strip()
    
    # Limpiar markdown si existe
    if result.startswith("```json"):
        result = result[7:]
    if result.endswith("```"):
        result = result[:-3]
    
    questions_data = json.loads(result.strip())
    
    # Formatear salida
    output = []
    output.append("═" * 80)
    output.append("💬 PREGUNTAS DE ENTREVISTA PERSONALIZADAS")
    output.append("═" * 80)
    output.append("")
    output.append(f"📄 Candidato: {cv_analysis.summary[:100]}...")
    output.append(f"📋 Posición: {jd_analysis.summary[:100]}...")
    output.append("")
    output.append("═" * 80)
    
    # Preguntas técnicas
    output.append("\n🔧 PREGUNTAS TÉCNICAS")
    output.append("─" * 80)
    for idx, q in enumerate(questions_data.get('tecnicas', []), 1):
        output.append(f"\n{idx}. {q['pregunta']}")
        output.append(f"   Objetivo: {q['objetivo']}")
        output.append(f"   Respuesta esperada: {q['respuesta_esperada']}")
    
    # Preguntas de experiencia
    output.append("\n\n💼 PREGUNTAS SOBRE EXPERIENCIA")
    output.append("─" * 80)
    for idx, q in enumerate(questions_data.get('experiencia', []), 1):
        output.append(f"\n{idx}. {q['pregunta']}")
        output.append(f"   Objetivo: {q['objetivo']}")
        output.append(f"   Respuesta esperada: {q['respuesta_esperada']}")
    
    # Preguntas situacionales
    output.append("\n\n🎯 PREGUNTAS SITUACIONALES")
    output.append("─" * 80)
    for idx, q in enumerate(questions_data.get('situacionales', []), 1):
        output.append(f"\n{idx}. {q['pregunta']}")
        output.append(f"   Objetivo: {q['objetivo']}")
        output.append(f"   Respuesta esperada: {q['respuesta_esperada']}")
    
    # Preguntas de cultura
    output.append("\n\n🏢 PREGUNTAS DE CULTURA FIT")
    output.append("─" * 80)
    for idx, q in enumerate(questions_data.get('cultura', []), 1):
        output.append(f"\n{idx}. {q['pregunta']}")
        output.append(f"   Objetivo: {q['objetivo']}")
        output.append(f"   Respuesta esperada: {q['respuesta_esperada']}")
    
    output.append("\n" + "═" * 80)
    output.append("✅ Preguntas generadas exitosamente")
    output.append("═" * 80)
    
    # Guardar archivo
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write('\n'.join(output))
    
    # Mostrar en consola
    print('\n'.join(output))
    
    logger.info(f"\n📁 Preguntas guardadas en: {output_file}")


def main():
    parser = argparse.ArgumentParser(
        description='💬 Generador de Preguntas de Entrevista - IAgentek'
    )
    
    parser.add_argument('--cv', type=str, help='Archivo PDF del CV')
    parser.add_argument('--cv-text', type=str, help='Texto del CV (alternativa a --cv)')
    parser.add_argument('--vacante', type=str, required=True, help='Archivo .txt con la vacante')
    parser.add_argument('--output', type=str, default='preguntas_entrevista.txt', help='Archivo de salida')
    
    args = parser.parse_args()
    
    # Obtener texto del CV
    if args.cv:
        cv_path = Path(args.cv)
        if not cv_path.exists():
            logger.error(f"❌ CV no encontrado: {args.cv}")
            sys.exit(1)
        
        with open(cv_path, 'rb') as f:
            cv_bytes = f.read()
        
        pdf_service = PDFService()
        cv_text = pdf_service.extract_text(cv_bytes)
    elif args.cv_text:
        cv_text = args.cv_text
    else:
        logger.error("❌ Debes proporcionar --cv o --cv-text")
        sys.exit(1)
    
    # Leer vacante
    vacante_path = Path(args.vacante)
    if not vacante_path.exists():
        logger.error(f"❌ Vacante no encontrada: {args.vacante}")
        sys.exit(1)
    
    with open(vacante_path, 'r', encoding='utf-8') as f:
        vacante_text = f.read()
    
    # Generar preguntas
    asyncio.run(generate_interview_questions(cv_text, vacante_text, args.output))


if __name__ == "__main__":
    main()

