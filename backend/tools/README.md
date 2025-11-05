# 🛠️ Herramientas IA - IAgentek Talent Matcher

Colección de herramientas que aprovechan tu API de OpenAI para funcionalidades avanzadas.

---

## 📋 Herramientas Disponibles

### 1️⃣ **Validador de API Key** ✅
Verifica que tu API de OpenAI esté correctamente configurada.

```bash
python tools/validate_api.py
```

**Verifica**:
- ✅ Formato correcto de la API key
- ✅ Conexión con OpenAI
- ✅ Funcionalidad de GPT-3.5
- ✅ Funcionalidad de embeddings

---

### 2️⃣ **Analizador Batch** 📊
Analiza múltiples CVs contra una vacante de una sola vez.

```bash
python tools/batch_analyzer.py --vacante vacante.txt --cvs carpeta_cvs/ --output resultados.csv
```

**Parámetros**:
- `--vacante`: Archivo .txt con la descripción de la vacante
- `--cvs`: Carpeta con archivos PDF de CVs
- `--output`: Archivo CSV de salida (opcional)

**Salida**: CSV con ranking de candidatos por score

**Ejemplo**:
```bash
# Analizar 50 CVs
python tools/batch_analyzer.py \
  --vacante vacantes/dev_python.txt \
  --cvs cvs_recibidos/ \
  --output ranking_python_dev.csv
```

---

### 3️⃣ **Generador de Preguntas de Entrevista** 💬
Crea preguntas personalizadas basadas en el CV y la vacante.

```bash
python tools/interview_generator.py --cv cv.pdf --vacante vacante.txt --output preguntas.txt
```

**Parámetros**:
- `--cv`: Archivo PDF del CV
- `--cv-text`: Texto del CV (alternativa a --cv)
- `--vacante`: Archivo .txt con la vacante
- `--output`: Archivo de salida

**Genera**:
- 5 preguntas técnicas específicas
- 3 preguntas sobre experiencia
- 2 preguntas situacionales
- 2 preguntas de cultura fit

**Ejemplo**:
```bash
python tools/interview_generator.py \
  --cv candidatos/juan_perez.pdf \
  --vacante vacantes/dev_python.txt \
  --output entrevistas/juan_perez_preguntas.txt
```

---

### 4️⃣ **Comparador de Candidatos** 🔄
Compara hasta 5 candidatos lado a lado con análisis detallado.

```bash
python tools/candidate_comparator.py \
  --vacante vacante.txt \
  --cv1 candidato1.pdf \
  --cv2 candidato2.pdf \
  --cv3 candidato3.pdf
```

**Parámetros**:
- `--vacante`: Archivo .txt con la vacante
- `--cv1`, `--cv2`, `--cv3`, `--cv4`, `--cv5`: CVs a comparar
- `--output`: Archivo de salida

**Genera**:
- 🏆 Ranking de candidatos
- 📊 Análisis detallado por candidato
- 📈 Tabla comparativa
- 🎖️ Recomendación final

**Ejemplo**:
```bash
python tools/candidate_comparator.py \
  --vacante vacantes/dev_python.txt \
  --cv1 candidatos/juan.pdf \
  --cv2 candidatos/maria.pdf \
  --cv3 candidatos/carlos.pdf \
  --output comparacion.txt
```

---

### 5️⃣ **Generador de Vacantes** 📝
Crea descripciones profesionales de vacantes desde una idea simple.

```bash
python tools/job_description_generator.py "Desarrollador Python senior para fintech"
```

**Parámetros**:
- `idea`: Idea simple de la vacante (texto directo)
- `--input`: Archivo con la idea
- `--output`: Archivo de salida

**Genera**:
- Título profesional
- Resumen ejecutivo
- Responsabilidades
- Requisitos (obligatorios y deseables)
- Habilidades técnicas y blandas
- Beneficios
- Detalles de la posición

**Ejemplo**:
```bash
# Desde texto directo
python tools/job_description_generator.py \
  "Desarrollador Full Stack para startup de ecommerce" \
  --output vacante_fullstack.txt

# Desde archivo
python tools/job_description_generator.py \
  --input idea_vacante.txt \
  --output vacante_completa.txt
```

---

## 🚀 Instalación

### 1. Instalar dependencias adicionales

```bash
cd backend
pip install -r tools/requirements_tools.txt
```

### 2. Verificar API Key

```bash
python tools/validate_api.py
```

Si ves ✅ en todos los tests, ¡estás listo!

---

## 💡 Casos de Uso

### Caso 1: Proceso de Selección Completo

```bash
# 1. Generar vacante profesional
python tools/job_description_generator.py \
  "Data Scientist con experiencia en ML" \
  --output vacante_ds.txt

# 2. Analizar todos los CVs recibidos
python tools/batch_analyzer.py \
  --vacante vacante_ds.txt \
  --cvs cvs_recibidos/ \
  --output ranking_ds.csv

# 3. Comparar los top 3 candidatos
python tools/candidate_comparator.py \
  --vacante vacante_ds.txt \
  --cv1 top1.pdf \
  --cv2 top2.pdf \
  --cv3 top3.pdf \
  --output comparacion_top3.txt

# 4. Generar preguntas para el finalista
python tools/interview_generator.py \
  --cv finalista.pdf \
  --vacante vacante_ds.txt \
  --output preguntas_finalista.txt
```

### Caso 2: Análisis Rápido

```bash
# Analizar 10 CVs y obtener ranking
python tools/batch_analyzer.py \
  --vacante vacante.txt \
  --cvs cvs/ \
  --output resultados.csv

# Ver el CSV en Excel o Google Sheets
```

### Caso 3: Preparación de Entrevista

```bash
# Para cada candidato a entrevistar
python tools/interview_generator.py \
  --cv candidato.pdf \
  --vacante vacante.txt \
  --output preguntas_candidato.txt
```

---

## 📊 Ejemplos de Salida

### Batch Analyzer (CSV)

```csv
Archivo,Score Final,Similitud Semántica,Keywords Overlap,Experience Match,Recomendaciones
juan_perez.pdf,0.892,0.910,0.880,0.850,Certificación AWS | Más proyectos de ML
maria_garcia.pdf,0.856,0.870,0.845,0.850,Experiencia en cloud | Dominio de Docker
```

### Comparador de Candidatos (TXT)

```
═══════════════════════════════════════════════════════════════
🔄 COMPARACIÓN DE CANDIDATOS
═══════════════════════════════════════════════════════════════

🏆 RANKING DE CANDIDATOS
─────────────────────────────────────────────────────────────
🥇 1. Juan Pérez                              Score: 0.892
🥈 2. María García                            Score: 0.856
🥉 3. Carlos López                            Score: 0.823

📊 ANÁLISIS DETALLADO POR CANDIDATO
...
```

### Generador de Preguntas (TXT)

```
═══════════════════════════════════════════════════════════════
💬 PREGUNTAS DE ENTREVISTA PERSONALIZADAS
═══════════════════════════════════════════════════════════════

🔧 PREGUNTAS TÉCNICAS

1. Explica cómo implementarías un sistema de caché distribuido...
   Objetivo: Evaluar conocimiento de arquitecturas distribuidas
   Respuesta esperada: Redis, Memcached, estrategias de invalidación
...
```

---

## ⚡ Tips de Uso

### 1. Optimizar Costos

```python
# Para análisis batch grandes, procesa en grupos
# Ejemplo: analizar de 10 en 10 CVs
```

### 2. Organización de Archivos

```
proyecto/
├── vacantes/
│   ├── dev_python.txt
│   └── data_scientist.txt
├── cvs_recibidos/
│   ├── cv1.pdf
│   └── cv2.pdf
├── resultados/
│   ├── ranking_dev.csv
│   └── comparaciones/
└── entrevistas/
    └── preguntas/
```

### 3. Automatización

```bash
# Script bash para procesar múltiples vacantes
for vacante in vacantes/*.txt; do
    nombre=$(basename "$vacante" .txt)
    python tools/batch_analyzer.py \
        --vacante "$vacante" \
        --cvs "cvs_recibidos/" \
        --output "resultados/${nombre}_ranking.csv"
done
```

---

## 🐛 Troubleshooting

### "OpenAI API Error"

✅ Verifica tu API key:
```bash
python tools/validate_api.py
```

### "Module not found"

✅ Instala dependencias:
```bash
pip install -r tools/requirements_tools.txt
```

### "No PDFs found"

✅ Verifica que la carpeta tenga archivos .pdf

### "Rate limit exceeded"

✅ Espera unos minutos o usa delays entre requests

---

## 💰 Costos Estimados

Por uso de herramientas:

| Herramienta | Costo Aproximado |
|-------------|------------------|
| Validador | ~$0.001 (test simple) |
| Batch Analyzer (50 CVs) | ~$0.25 - $0.50 |
| Interview Generator | ~$0.02 - $0.05 |
| Candidate Comparator (3 CVs) | ~$0.015 - $0.03 |
| Job Generator | ~$0.01 - $0.02 |

**Total proceso completo**: ~$0.30 - $0.60

---

## 📝 Próximas Herramientas

Ideas para futuras herramientas:

- [ ] Detector de Red Flags en CVs
- [ ] Analizador de Soft Skills
- [ ] Predictor de Éxito en el Puesto
- [ ] Generador de Reportes PDF
- [ ] Chatbot de Screening Automático
- [ ] Recomendador de Capacitación
- [ ] Analizador de Cultura Fit

---

## 🤝 Contribuir

¿Tienes ideas para nuevas herramientas? ¡Compártelas!

---

**Desarrollado con 🚀 por IAgentek**

