# Project Brief: IAgentek Talent Matcher

**Analista:** NXT Analyst v3.8.0
**Fecha:** 2026-03-23
**Prioridad:** P1 (producto viable, alto potencial de mercado)

---

## 1. Propuesta de Valor de Negocio

**Problema:** Los reclutadores invierten 6-30 segundos por CV en screening manual, procesando cientos por vacante. Los ATS tradicionales usan keyword matching binario que descarta candidatos validos y no entiende sinonimos, tecnologias relacionadas ni contexto de seniority.

**Solucion:** IAgentek Talent Matcher automatiza la evaluacion inicial de candidatos con un motor de matching de 4 capas (exact > substring > fuzzy/Levenshtein > semantic/taxonomy) con ponderacion TF-IDF y bonuses contextuales. Cada analisis tarda ~15-20 segundos e incluye score de afinidad, skills categorizadas, analisis de experiencia y resumen ejecutivo generado por IA.

**Beneficiarios directos:**
- **Reclutadores/RRHH:** Reducen screening de horas a minutos.
- **Candidatos:** Evaluacion mas justa que reconoce skills transferibles.
- **Empresas:** Menor time-to-hire y mejor calidad de shortlists.

---

## 2. Usuarios Objetivo

| Persona | Descripcion | Necesidad Principal |
|---------|-------------|---------------------|
| **Recruiter Rita** (25-40, tech-savviness alto) | Reclutadora interna, empresa mediana-grande, 100-300 CVs por vacante | Reducir screening de 3h a 15min sin sacrificar calidad |
| **Agency Alex** (30-45, tech-savviness medio) | Consultor en agencia de headhunting multi-industria, 10-20 vacantes simultaneas | Herramienta universal que funcione sin configuracion por rol |
| **HR Manager Maria** (35-50, tech-savviness medio) | Gerente de RRHH en PYME sin equipo de reclutamiento dedicado | Ranking rapido sin curva de aprendizaje |

---

## 3. Ventajas Competitivas

1. **Matching multinivel, no binario.** 4 capas (exact, substring, fuzzy, semantic) con TF-IDF. Los ATS convencionales usan keyword exacto.
2. **Universalidad sectorial.** Taxonomy de 1000+ terminos en 60+ categorias (tech, salud, legal, educacion, finanzas, manufactura, etc.) con soporte bilingue ES/EN.
3. **Enriquecimiento multi-fuente.** Scraping de GitHub y portfolios, GPT-4o Vision para imagenes en CVs, extraccion automatica de URLs.
4. **Zero-config.** No requiere entrenamiento ni configuracion por vacante. Funciona desde el primer CV.
5. **Resumen ejecutivo IA.** GPT genera sintesis personalizada por candidato, no solo un numero.
6. **Stack moderno y escalable.** FastAPI async + pgvector + Supabase permite crecer sin re-arquitectura.

---

## 4. Posicionamiento de Mercado

**Segmento:** Mid-market entre ATS enterprise (Workday, SuccessFactors) y resume parsers simples (Affinda, Sovren).

**Diferenciacion vs competencia:**
- vs **ATS (Greenhouse, Lever):** Estos gestionan pipeline pero no hacen matching inteligente.
- vs **Resume Parsers (Affinda, HireAbility):** Extraen datos pero no calculan afinidad contextual.
- vs **AI Matchers enterprise (Eightfold, Phenom):** Requieren datos historicos y contratos largos. IAgentek funciona desde el primer CV sin setup.

**Posicion:** "El reclutador IA que entiende contexto, no solo keywords."

---

## 5. Riesgos Clave de Negocio

| Riesgo | Severidad | Mitigacion |
|--------|-----------|------------|
| **Dependencia de OpenAI API** - Cambios de precio o deprecacion de modelos | Alta | Abstraer LLM provider; evaluar Llama/Mistral como fallback |
| **Costo por analisis escala linealmente** - GPT-3.5 + GPT-4o Vision + embeddings por match | Alta | Caching de embeddings, batch processing, modelos mas economicos para parsing |
| **Sin autenticacion ni multi-tenancy** - Endpoint publico sin auth, rate limiting ni aislamiento | Alta | Implementar JWT/API keys, rate limiting y tenant isolation pre-lanzamiento |
| **Sesgo algoritmico** - GPT puede introducir sesgos; implicaciones legales (EU AI Act, NYC LL144) | Media | Auditorias de sesgo, logs de decisiones, mecanismo de apelacion |
| **Privacidad de datos** - CVs contienen datos personales sensibles (GDPR/LFPDPPP) | Media | Politica de retencion, consentimiento explicito, cifrado at-rest, derecho al olvido |

---

## 6. Oportunidades de Revenue y Crecimiento

1. **SaaS freemium.** Free (5 matches/mes), Pro $49/mes (500 matches), Enterprise custom. Costo por match: ~$0.02-0.05.
2. **API-as-a-Service.** Vender el endpoint de matching a otros ATS, job boards o agencias.
3. **Bulk analysis.** Subir 50-200 CVs contra una vacante, recibir ranking ordenado. Caso de uso principal de agencias.
4. **Integraciones ATS.** Plugins para Greenhouse, Lever, BambooHR como "motor de matching" embebido.
5. **Analytics de mercado laboral.** Datos anonimizados para insights: "top 10 skills demandadas en tu industria este mes."
6. **White-label.** Plataforma como marca blanca para agencias de reclutamiento.

---

## 7. Features Recomendadas para V2

| Prioridad | Feature | Razon |
|-----------|---------|-------|
| P0 | **Autenticacion y multi-tenancy** | Requisito para uso comercial. JWT + API keys + tenant isolation. |
| P0 | **Bulk upload (N CVs vs 1 vacante)** | Feature mas demandada. Ranking ordenado de candidatos. |
| P0 | **Rate limiting y quotas** | Proteccion contra abuso; base para modelo freemium/paid. |
| P1 | **Dashboard de historial** | Ver matches anteriores, comparar candidatos, exportar shortlists. |
| P1 | **Caching de embeddings** | Reducir costos OpenAI 40-60% reutilizando embeddings de vacantes. |
| P1 | **Explicabilidad del score** | Mostrar al reclutador POR QUE: skills matched, gaps, bonuses aplicados. |
| P2 | **Integracion ATS (Greenhouse, Lever)** | Ampliar mercado sin cambiar workflow del reclutador. |
| P2 | **Multi-idioma en UI** | Backend ya es bilingue ES/EN; frontend debe seguir. |
| P2 | **LLM fallback open-source** | Reducir dependencia OpenAI; opcion on-premise para enterprise. |

---

## 8. Metricas de Exito Sugeridas

| Metrica | Target |
|---------|--------|
| Precision del matching (top-5 entrevistados) | >70% |
| Time-to-shortlist por candidato | <30 segundos |
| Costo por match (API calls) | <$0.05 |
| Retencion mensual de usuarios | >40% |
| NPS de reclutadores | >50 |

---

## 9. Siguiente Paso

Pasar este brief a **NXT PM** para crear el PRD de V2, priorizando autenticacion, bulk upload y rate limiting como foundation features antes de lanzamiento comercial.

---

*NXT Analyst - Datos, No Suposiciones*
