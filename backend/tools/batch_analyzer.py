"""
🚀 ANALIZADOR BATCH DE CVs
Analiza múltiples CVs contra una vacante de una sola vez

Uso:
    python tools/batch_analyzer.py --vacante vacante.txt --cvs carpeta_cvs/ --output resultados.csv
"""
import sys
import os
import asyncio
import pandas as pd
from pathlib import Path
from datetime import datetime

# Agregar parent al path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from app.services.matching_service import MatchingService
import argparse
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


async def analyze_multiple_cvs(vacante_text: str, cv_folder: Path, output_file: str):
    """
    Analiza múltiples CVs contra una vacante

    Args:
        vacante_text: Texto de la descripción de la vacante
        cv_folder: Carpeta con archivos PDF de CVs
        output_file: Archivo CSV de salida
    """
    matching_service = MatchingService()
    
    # Buscar todos los PDFs en la carpeta
    pdf_files = list(cv_folder.glob("*.pdf"))
    
    if not pdf_files:
        logger.error(f"❌ No se encontraron archivos PDF en {cv_folder}")
        return
    
    logger.info(f"📊 Analizando {len(pdf_files)} CVs...")
    logger.info(f"📄 Vacante: {vacante_text[:100]}...")
    
    results = []
    
    for idx, pdf_file in enumerate(pdf_files, 1):
        try:
            logger.info(f"[{idx}/{len(pdf_files)}] Analizando: {pdf_file.name}")
            
            # Leer PDF
            with open(pdf_file, 'rb') as f:
                cv_bytes = f.read()
            
            # Analizar
            result = await matching_service.match_cv_with_job(
                cv_file_bytes=cv_bytes,
                vacante_text=vacante_text
            )
            
            # Guardar resultado
            results.append({
                'Archivo': pdf_file.name,
                'Score Final': result.score_final,
                'Similitud Semántica': next(
                    (item.score for item in result.items if item.metodo == 'semantic_similarity'),
                    0
                ),
                'Keywords Overlap': next(
                    (item.score for item in result.items if item.metodo == 'keywords_overlap'),
                    0
                ),
                'Experience Match': next(
                    (item.score for item in result.items if item.metodo == 'experience_match'),
                    0
                ),
                'Recomendaciones': ' | '.join(result.recomendaciones),
                'Timestamp': result.timestamp
            })
            
            logger.info(f"✅ Score: {result.score_final}")
            
        except Exception as e:
            logger.error(f"❌ Error con {pdf_file.name}: {e}")
            results.append({
                'Archivo': pdf_file.name,
                'Score Final': 0.0,
                'Error': str(e)
            })
    
    # Crear DataFrame y ordenar por score
    df = pd.DataFrame(results)
    df = df.sort_values('Score Final', ascending=False)
    
    # Guardar CSV
    df.to_csv(output_file, index=False, encoding='utf-8-sig')
    
    logger.info(f"\n{'='*80}")
    logger.info(f"✅ ANÁLISIS COMPLETADO")
    logger.info(f"{'='*80}")
    logger.info(f"📊 Total CVs analizados: {len(pdf_files)}")
    logger.info(f"✅ CVs exitosos: {len([r for r in results if 'Error' not in r])}")
    logger.info(f"❌ CVs con error: {len([r for r in results if 'Error' in r])}")
    logger.info(f"📁 Resultados guardados en: {output_file}")
    logger.info(f"\n🏆 TOP 5 CANDIDATOS:")
    logger.info(f"{'-'*80}")
    
    for idx, row in df.head(5).iterrows():
        logger.info(f"{idx+1}. {row['Archivo']:40} Score: {row['Score Final']:.3f}")
    
    logger.info(f"{'='*80}\n")


def main():
    parser = argparse.ArgumentParser(
        description='🚀 Analizador Batch de CVs - IAgentek Talent Matcher'
    )
    
    parser.add_argument(
        '--vacante',
        type=str,
        required=True,
        help='Archivo .txt con la descripción de la vacante'
    )
    
    parser.add_argument(
        '--cvs',
        type=str,
        required=True,
        help='Carpeta con archivos PDF de CVs'
    )
    
    parser.add_argument(
        '--output',
        type=str,
        default=None,
        help='Archivo CSV de salida (por defecto: resultados_TIMESTAMP.csv)'
    )
    
    args = parser.parse_args()
    
    # Validar vacante
    vacante_path = Path(args.vacante)
    if not vacante_path.exists():
        logger.error(f"❌ Archivo de vacante no encontrado: {args.vacante}")
        sys.exit(1)
    
    # Leer vacante
    with open(vacante_path, 'r', encoding='utf-8') as f:
        vacante_text = f.read()
    
    # Validar carpeta de CVs
    cvs_folder = Path(args.cvs)
    if not cvs_folder.exists() or not cvs_folder.is_dir():
        logger.error(f"❌ Carpeta de CVs no encontrada: {args.cvs}")
        sys.exit(1)
    
    # Nombre de salida
    if args.output:
        output_file = args.output
    else:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = f"resultados_{timestamp}.csv"
    
    # Ejecutar análisis
    asyncio.run(analyze_multiple_cvs(vacante_text, cvs_folder, output_file))


if __name__ == "__main__":
    main()

