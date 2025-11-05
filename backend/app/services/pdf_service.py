"""
Servicio para procesamiento de archivos PDF
"""
import PyPDF2
import pdfplumber
from typing import Optional, List, Dict
import logging
import io
import base64
from PIL import Image

logger = logging.getLogger(__name__)


class PDFService:
    """Servicio para extraer texto de archivos PDF"""

    @staticmethod
    def extract_text_pypdf2(file_bytes: bytes) -> str:
        """
        Extrae texto de PDF usando PyPDF2 (método rápido)

        Args:
            file_bytes: Bytes del archivo PDF

        Returns:
            Texto extraído del PDF
        """
        try:
            import io

            pdf_file = io.BytesIO(file_bytes)
            reader = PyPDF2.PdfReader(pdf_file)
            text = ""

            for page in reader.pages:
                text += page.extract_text() + "\n"

            return text.strip()
        except Exception as e:
            logger.error(f"Error extrayendo texto con PyPDF2: {e}")
            raise

    @staticmethod
    def extract_text_pdfplumber(file_bytes: bytes) -> str:
        """
        Extrae texto de PDF usando pdfplumber (más preciso)

        Args:
            file_bytes: Bytes del archivo PDF

        Returns:
            Texto extraído del PDF
        """
        try:
            import io

            pdf_file = io.BytesIO(file_bytes)
            text = ""

            with pdfplumber.open(pdf_file) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"

            return text.strip()
        except Exception as e:
            logger.error(f"Error extrayendo texto con pdfplumber: {e}")
            raise

    @staticmethod
    def extract_text(file_bytes: bytes, method: str = "pdfplumber") -> str:
        """
        Extrae texto de PDF usando el método especificado

        Args:
            file_bytes: Bytes del archivo PDF
            method: Método a usar ('pypdf2' o 'pdfplumber')

        Returns:
            Texto extraído del PDF

        Raises:
            ValueError: If extracted text is empty (possibly a scanned/image-only PDF)
        """
        if method == "pypdf2":
            text = PDFService.extract_text_pypdf2(file_bytes)
        else:
            text = PDFService.extract_text_pdfplumber(file_bytes)

        if not text or not text.strip():
            raise ValueError(
                "No se pudo extraer texto del PDF. El archivo puede ser una imagen escaneada "
                "o un PDF basado en imágenes. Considere usar un servicio de OCR (como Tesseract "
                "o Amazon Textract) para extraer texto de documentos escaneados, o proporcione "
                "el texto del CV directamente usando el campo cv_text."
            )

        return text

    @staticmethod
    def extract_images_from_pdf(file_bytes: bytes, max_images: int = 10) -> List[str]:
        """
        Extrae imágenes del PDF y las convierte a base64 para análisis con GPT-4 Vision
        
        Args:
            file_bytes: Bytes del archivo PDF
            max_images: Número máximo de imágenes a extraer (para limitar costos)
            
        Returns:
            Lista de imágenes en formato base64
        """
        images_base64 = []
        
        try:
            pdf_file = io.BytesIO(file_bytes)
            
            with pdfplumber.open(pdf_file) as pdf:
                for page_num, page in enumerate(pdf.pages):
                    if len(images_base64) >= max_images:
                        break
                        
                    # Extraer imágenes de la página
                    if hasattr(page, 'images') and page.images:
                        for img_info in page.images:
                            if len(images_base64) >= max_images:
                                break
                            
                            try:
                                # Obtener coordenadas de la imagen
                                x0, y0 = img_info['x0'], img_info['top']
                                x1, y1 = img_info['x1'], img_info['bottom']
                                
                                # Extraer la imagen como PIL Image
                                img = page.within_bbox((x0, y0, x1, y1)).to_image(resolution=150)
                                
                                # Convertir a PIL Image
                                pil_image = img.original
                                
                                # Redimensionar si es muy grande (para reducir costos)
                                max_size = 800
                                if pil_image.width > max_size or pil_image.height > max_size:
                                    pil_image.thumbnail((max_size, max_size), Image.Resampling.LANCZOS)
                                
                                # Convertir a base64
                                buffer = io.BytesIO()
                                pil_image.save(buffer, format='PNG')
                                img_base64 = base64.b64encode(buffer.getvalue()).decode('utf-8')
                                
                                images_base64.append(img_base64)
                                
                            except Exception as img_error:
                                logger.warning(f"Error extrayendo imagen de página {page_num}: {img_error}")
                                continue
            
            logger.info(f"✅ Se extrajeron {len(images_base64)} imágenes del PDF")
            return images_base64
            
        except Exception as e:
            logger.error(f"Error extrayendo imágenes del PDF: {e}")
            return []

