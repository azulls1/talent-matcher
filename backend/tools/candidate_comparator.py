"""
🔄 COMPARADOR DE CANDIDATOS
Compara múltiples candidatos lado a lado con análisis detallado

Uso:
    python tools/candidate_comparator.py --vacante vacante.txt --cv1 cv1.pdf --cv2 cv2.pdf --cv3 cv3.pdf
"""
import sys
import os
import asyncio
from pathlib import Path
from datetime import datetime

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from app.services.matching_service import MatchingService
from app.services.pdf_service import PDFService
import argparse
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


async def compare_candidates(vacante_text: str, cv_files: list, output_file: str):
    """
    Compara múltiples candidatos

    Args:
        vacante_text: Texto de la vacante
        cv_files: Lista de archivos PDF de CVs
        output_file: Archivo de salida
    """
    matching_service = MatchingService()
    pdf_service = PDFService()
    
    logger.info(f"🔄 Comparando {len(cv_files)} candidatos...\n")
    
    candidates = []
    
    for idx, cv_file in enumerate(cv_files, 1):
        try:
            logger.info(f"[{idx}/{len(cv_files)}] Analizando: {cv_file}")
            
            with open(cv_file, 'rb') as f:
                cv_bytes = f.read()
            
            # Extraer texto para mostrar preview
            cv_text = pdf_service.extract_text(cv_bytes)
            
            # Analizar
            result = await matching_service.match_cv_with_job(
                cv_file_bytes=cv_bytes,
                vacante_text=vacante_text
            )
            
            candidates.append({
                'nombre': Path(cv_file).stem,
                'archivo': cv_file,
                'texto': cv_text[:200],  # Preview
                'result': result
            })
            
            logger.info(f"✅ Score: {result.score_final}\n")
            
        except Exception as e:
            logger.error(f"❌ Error con {cv_file}: {e}\n")
    
    # Ordenar por score
    candidates.sort(key=lambda x: x['result'].score_final, reverse=True)
    
    # Generar reporte
    output = []
    output.append("═" * 100)
    output.append("🔄 COMPARACIÓN DE CANDIDATOS")
    output.append("═" * 100)
    output.append(f"\n📋 Vacante: {vacante_text[:150]}...")
    output.append(f"📊 Total candidatos: {len(candidates)}")
    output.append(f"⏰ Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    output.append("\n" + "═" * 100)
    
    # Ranking
    output.append("\n🏆 RANKING DE CANDIDATOS")
    output.append("─" * 100)
    for idx, candidate in enumerate(candidates, 1):
        score = candidate['result'].score_final
        medal = "🥇" if idx == 1 else "🥈" if idx == 2 else "🥉" if idx == 3 else "  "
        output.append(f"{medal} {idx}. {candidate['nombre']:40} Score: {score:.3f}")
    
    # Análisis detallado por candidato
    output.append("\n\n" + "═" * 100)
    output.append("📊 ANÁLISIS DETALLADO POR CANDIDATO")
    output.append("═" * 100)
    
    for idx, candidate in enumerate(candidates, 1):
        result = candidate['result']
        
        output.append(f"\n\n{'─' * 100}")
        output.append(f"Candidato #{idx}: {candidate['nombre']}")
        output.append(f"{'─' * 100}")
        
        # Score final
        output.append(f"\n🎯 SCORE FINAL: {result.score_final:.3f}")
        
        # Desglose
        output.append(f"\n📊 Desglose de Scores:")
        for item in result.items:
            bar = "█" * int(item.score * 20)
            output.append(f"   {item.metodo:25} {item.score:.3f} {bar}")
        
        # Recomendaciones
        output.append(f"\n💡 Recomendaciones:")
        for rec in result.recomendaciones:
            output.append(f"   • {rec}")
    
    # Tabla comparativa
    output.append("\n\n" + "═" * 100)
    output.append("📊 TABLA COMPARATIVA")
    output.append("═" * 100)
    
    # Header
    output.append(f"\n{'Candidato':30} {'Score Final':12} {'Semántica':12} {'Keywords':12} {'Experiencia':12}")
    output.append("─" * 100)
    
    for candidate in candidates:
        result = candidate['result']
        semantic = next((i.score for i in result.items if i.metodo == 'semantic_similarity'), 0)
        keywords = next((i.score for i in result.items if i.metodo == 'keywords_overlap'), 0)
        experience = next((i.score for i in result.items if i.metodo == 'experience_match'), 0)
        
        output.append(
            f"{candidate['nombre'][:28]:30} "
            f"{result.score_final:11.3f} "
            f"{semantic:11.3f} "
            f"{keywords:11.3f} "
            f"{experience:11.3f}"
        )
    
    # Recomendación final
    output.append("\n\n" + "═" * 100)
    output.append("🎖️ RECOMENDACIÓN FINAL")
    output.append("═" * 100)
    
    best = candidates[0]
    output.append(f"\n🥇 Candidato recomendado: {best['nombre']}")
    output.append(f"📊 Score: {best['result'].score_final:.3f}")
    output.append(f"\n🎯 Razones:")
    
    # Análisis de fortalezas
    best_result = best['result']
    strengths = []
    for item in best_result.items:
        if item.score >= 0.80:
            strengths.append(f"   ✅ Excelente {item.metodo.replace('_', ' ')}: {item.score:.3f}")
        elif item.score >= 0.70:
            strengths.append(f"   ✓ Buen {item.metodo.replace('_', ' ')}: {item.score:.3f}")
    
    output.extend(strengths)
    
    # Áreas de atención
    if len(candidates) > 1:
        output.append(f"\n📝 Otros candidatos a considerar:")
        for candidate in candidates[1:3]:  # Top 3
            output.append(f"   • {candidate['nombre']}: Score {candidate['result'].score_final:.3f}")
    
    output.append("\n" + "═" * 100)
    output.append("✅ Comparación completada")
    output.append("═" * 100)
    
    # Guardar y mostrar
    report = '\n'.join(output)
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(report)
    
    print(report)
    logger.info(f"\n📁 Reporte guardado en: {output_file}")


def main():
    parser = argparse.ArgumentParser(
        description='🔄 Comparador de Candidatos - IAgentek'
    )
    
    parser.add_argument('--vacante', type=str, required=True, help='Archivo .txt con la vacante')
    parser.add_argument('--cv1', type=str, required=True, help='CV del candidato 1 (PDF)')
    parser.add_argument('--cv2', type=str, help='CV del candidato 2 (PDF)')
    parser.add_argument('--cv3', type=str, help='CV del candidato 3 (PDF)')
    parser.add_argument('--cv4', type=str, help='CV del candidato 4 (PDF)')
    parser.add_argument('--cv5', type=str, help='CV del candidato 5 (PDF)')
    parser.add_argument('--output', type=str, default='comparacion_candidatos.txt', help='Archivo de salida')
    
    args = parser.parse_args()
    
    # Leer vacante
    vacante_path = Path(args.vacante)
    if not vacante_path.exists():
        logger.error(f"❌ Vacante no encontrada: {args.vacante}")
        sys.exit(1)
    
    with open(vacante_path, 'r', encoding='utf-8') as f:
        vacante_text = f.read()
    
    # Recolectar CVs
    cv_files = []
    for i in range(1, 6):
        cv_arg = getattr(args, f'cv{i}', None)
        if cv_arg:
            cv_path = Path(cv_arg)
            if not cv_path.exists():
                logger.error(f"❌ CV no encontrado: {cv_arg}")
                sys.exit(1)
            cv_files.append(str(cv_path))
    
    if len(cv_files) < 2:
        logger.error("❌ Debes proporcionar al menos 2 CVs para comparar")
        sys.exit(1)
    
    # Comparar
    asyncio.run(compare_candidates(vacante_text, cv_files, args.output))


if __name__ == "__main__":
    main()

