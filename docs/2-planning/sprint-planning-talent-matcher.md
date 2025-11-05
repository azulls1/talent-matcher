# Sprint Planning: IAgentek Talent Matcher - Hardening & Production Readiness

> **Generado por:** NXT Scrum Master v3.8.0
> **Fecha:** 2026-03-23
> **Proyecto:** IAgentek Talent Matcher
> **Duracion total:** 6 semanas (3 sprints x 2 semanas)
> **Contexto:** Solo developer + AI agents (NXT framework)

---

## 1. Team Velocity Estimate

| Factor | Valor |
|--------|-------|
| **Developer** | 1 (solo) + AI agents |
| **Horas efectivas/dia** | 6h (de 8h jornada) |
| **Dias/sprint** | 10 (2 semanas) |
| **Capacidad bruta** | 60h/sprint |
| **Factor de focus** | 0.7 (interrupciones, research, context-switching) |
| **Capacidad neta** | 42h/sprint |
| **Story Point** | ~4h |
| **Velocity estimada** | 10 pts/sprint |
| **Buffer** | 15% para imprevistos |

> Nota: El AI agent multiplier (estimado 1.5x-2x) se compensa con el overhead de prompt engineering y revision de outputs. La velocity conservadora de 10 pts es apropiada para un proyecto sin historico previo.

---

## 2. Sprint 1 (Semanas 1-2): Security & Foundation

**Sprint Goal:** Eliminar vulnerabilidades de seguridad criticas y establecer la base de infraestructura para desarrollo profesional.

**Capacidad:** 10 story points

| ID | Story | Pts | Prioridad | Notas |
|----|-------|-----|-----------|-------|
| S1-1 | Rotar todos los secretos expuestos en git history (OpenAI, Supabase keys) y purgar del historial | 2 | CRITICA | Usar `git filter-repo` o BFG Repo Cleaner |
| S1-2 | Implementar gestion segura de secretos con `.env.example` sin valores reales, validar en startup | 1 | CRITICA | Ya existe `env.example.txt`, normalizar a `.env.example` |
| S1-3 | Implementar autenticacion basica (API key o JWT) en endpoints FastAPI | 3 | ALTA | Middleware + dependency injection |
| S1-4 | Agregar rate limiting al backend (slowapi o similar) | 2 | ALTA | Proteger contra abuso de OpenAI API |
| S1-5 | Configurar CI/CD basico con GitHub Actions (lint + build) | 2 | ALTA | Pipeline minimo: lint Python + build Angular |
| **Total** | | **10** | | |

### Dependencias Sprint 1
- S1-2 debe completarse antes de S1-3 (config segura antes de auth)
- S1-1 es independiente, puede hacerse en paralelo

### Criterios de Aceptacion Sprint 1
- [ ] No hay secretos reales en ningun archivo trackeado por git
- [ ] Backend rechaza requests sin autenticacion valida
- [ ] Rate limiting activo (ej: 10 req/min por IP)
- [ ] GitHub Actions pipeline pasa en green para lint + build

---

## 3. Sprint 2 (Semanas 3-4): Quality & Testing

**Sprint Goal:** Establecer cobertura de tests minima viable y monitoring basico para operar con confianza.

**Capacidad:** 10 story points

| ID | Story | Pts | Prioridad | Notas |
|----|-------|-----|-----------|-------|
| S2-1 | Tests unitarios backend: services (matching, pdf, openai mock) | 3 | ALTA | pytest + mock de OpenAI API |
| S2-2 | Tests de integracion backend: endpoints API (upload CV, match) | 3 | ALTA | TestClient de FastAPI + fixtures |
| S2-3 | Tests unitarios frontend: api.service.ts + match.component.ts | 2 | MEDIA | Jasmine/Karma ya incluidos en Angular |
| S2-4 | Agregar logging estructurado (JSON) + health check endpoint | 1 | ALTA | structlog o loguru; GET /health |
| S2-5 | Agregar caching de respuestas OpenAI (cache en memoria o Redis) | 1 | MEDIA | Evitar re-llamadas identicas a API |
| **Total** | | **10** | | |

### Dependencias Sprint 2
- S2-2 depende de S1-3 (tests deben incluir auth headers)
- S2-1 es independiente, puede empezar dia 1

### Criterios de Aceptacion Sprint 2
- [ ] Backend: coverage >= 60% en services/ y api/
- [ ] Frontend: tests pasando para api.service y match.component
- [ ] Health check endpoint responde 200 con status de dependencias
- [ ] Cache reduce llamadas a OpenAI en requests duplicados

---

## 4. Sprint 3 (Semanas 5-6): Features & Polish

**Sprint Goal:** Mejorar la experiencia del usuario con funcionalidades clave y preparar para produccion real.

**Capacidad:** 10 story points

| ID | Story | Pts | Prioridad | Notas |
|----|-------|-----|-----------|-------|
| S3-1 | UI: Historial de analisis - listar candidatos previamente analizados | 3 | ALTA | Leer de Supabase, nueva ruta /history |
| S3-2 | UI: Batch upload - subir multiples CVs a la vez con progreso | 3 | MEDIA | Queue en frontend, procesamiento secuencial en backend |
| S3-3 | Agregar routing Angular (pages: match, history, settings) | 2 | ALTA | Angular Router, lazy loading |
| S3-4 | Docker compose production-ready (build optimizado, env config) | 1 | MEDIA | Multi-stage build, no secrets en image |
| S3-5 | Error handling mejorado (frontend toast notifications, backend error codes) | 1 | MEDIA | Interceptor Angular + exception handlers FastAPI |
| **Total** | | **10** | | |

### Dependencias Sprint 3
- S3-1 y S3-3 deben coordinarse (routing necesario para history page)
- S3-4 depende de S1-2 (gestion de secretos resuelta)

### Criterios de Aceptacion Sprint 3
- [ ] Usuario puede ver listado de candidatos analizados previamente
- [ ] Upload de multiples CVs funciona con indicador de progreso
- [ ] Navegacion entre paginas funciona con URLs directas
- [ ] `docker compose up` levanta la app lista para produccion

---

## 5. Definition of Done

Toda story se considera "Done" cuando cumple:

### Codigo
- [ ] Implementado segun acceptance criteria de la story
- [ ] Sin warnings de linter (ruff para Python, eslint para Angular)
- [ ] Sin secretos hardcodeados
- [ ] Nombres claros y codigo autodocumentado

### Testing
- [ ] Tests unitarios escritos y pasando
- [ ] Coverage no decrece respecto al sprint anterior
- [ ] Test manual realizado por el developer

### Integracion
- [ ] CI/CD pipeline pasa en green (a partir de Sprint 1)
- [ ] Build de Docker exitoso (a partir de Sprint 3)
- [ ] No rompe funcionalidad existente (regression check)

### Documentacion
- [ ] README actualizado si hay cambios de setup
- [ ] Comentarios en codigo complejo
- [ ] API docs actualizados si hay endpoints nuevos

---

## 6. Risks & Mitigations

| # | Riesgo | Prob. | Impacto | Mitigacion |
|---|--------|-------|---------|------------|
| R1 | Purgar secretos de git history puede romper el repo o perder commits | Media | Alto | Hacer backup completo del repo antes. Practicar en un clone. |
| R2 | Rotar API keys de OpenAI/Supabase puede causar downtime | Baja | Alto | Rotar en horario off-peak. Tener nuevas keys listas antes de revocar las viejas. |
| R3 | Mockear OpenAI en tests es complejo (respuestas no deterministas) | Alta | Medio | Usar fixtures grabadas (VCR pattern). No testear la IA, testear la logica alrededor. |
| R4 | Solo developer = bus factor de 1 | Alta | Alto | Documentar decisiones. Commits atomicos. AI agents como "knowledge backup". |
| R5 | Scope creep en Sprint 3 (features nuevos) | Media | Medio | Sprint goal fijo. Todo lo que no quepa va al backlog. |
| R6 | Dependencia fuerte de OpenAI API (rate limits, costos, downtime) | Media | Alto | Cache agresivo (S2-5). Circuit breaker pattern. Alertas de gasto. |

---

## 7. Retrospective Questions

### Sprint 1 Retro (Security & Foundation)
1. La purga de secretos fue limpia? Quedaron residuos en el historial?
2. El mecanismo de auth elegido es suficiente para el caso de uso? Es demasiado?
3. El CI/CD pipeline da feedback rapido (<5 min)?
4. Cuanto tiempo se perdio en investigacion vs. implementacion?
5. Los AI agents ayudaron efectivamente en tareas de seguridad?

### Sprint 2 Retro (Quality & Testing)
1. El nivel de coverage alcanzado da confianza real o es "coverage cosmetico"?
2. Los mocks de OpenAI son mantenibles o fragiles?
3. El health check detectaria un problema real en produccion?
4. Se encontraron bugs al escribir tests? Cuantos?
5. El caching redujo costos de OpenAI de forma medible?

### Sprint 3 Retro (Features & Polish)
1. Las features nuevas se integraron sin romper lo existente?
2. El batch upload es suficientemente robusto para N candidatos?
3. Docker compose funciona en primera ejecucion en una maquina limpia?
4. Que quedo fuera que deberia priorizarse para el proximo ciclo?
5. El producto esta listo para un usuario real (no el developer)?

### Retro General del Ciclo (6 semanas)
1. La velocity de 10 pts/sprint fue realista? Subir o bajar?
2. Que agente NXT aporto mas valor? Cual menos?
3. Si empezaramos de nuevo, que hariamos diferente?
4. Cuales son los 3 items mas importantes para el proximo ciclo?

---

## Resumen Ejecutivo

```
Sprints:     3 (6 semanas total)
Velocity:    10 pts/sprint (30 pts total)
Prioridad:   Seguridad > Testing > Features
Riesgo top:  Secretos expuestos en git history (Sprint 1, dia 1)
Quick win:   Health check endpoint + rate limiting
Deuda:       Auth avanzada, monitoring, e2e tests (backlog futuro)
```

---

*Generado por NXT Scrum Master v3.8.0 - Equipos Empoderados, Entregas Continuas*
