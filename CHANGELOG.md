# Changelog

Todos los cambios notables en el proyecto NXT AI Framework seran documentados aqui.

El formato esta basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.0.0/),
y este proyecto adhiere a [Semantic Versioning](https://semver.org/lang/es/).

---

## [Unreleased]

### Added
- **Self-Healing Manager real**: CircuitBreaker, HealthMetrics, InputSanitizer, DelegationGuard (`herramientas/self_healing.py`)
- **CLI health/self-test**: `python herramientas/nxt_orchestrator_v3.py health` y `self-test`
- **Input sanitization**: XSS prevention, deduplication de decisions_log, limit de longitud
- **Delegation depth guard**: Previene loops infinitos de delegacion entre agentes (max depth: 5)
- **Sistema de Tracks (Web/Mobile)**: División clara de skills por tipo de proyecto sin duplicar agentes (`.nxt/tracks.yaml`)
- **SKILL-mobile-security**: OWASP MASVS, certificate pinning, secure storage, jailbreak detection, code obfuscation, API key protection (multi-platform)
- **SKILL-mobile-analytics**: Crash reporting, event tracking, funnels, A/B testing, OTA updates, feature flags, error boundaries (multi-platform)
- **SKILL-mobile-ux**: iOS HIG, Material Design 3, gestures, haptics, motion design, adaptive layouts, system integration, mobile accessibility, advanced notifications (multi-platform)
- **Fase 7 "Monitor" en workflow mobile**: Post-launch monitoring y observabilidad

### Changed
- **Skills**: 25 → 28 (+3 mobile: security, analytics, ux)
- **Mobile Track**: 4 → 7 skills, cobertura completa del ciclo (pre-dev → post-launch)
- **nxt-mobile agent**: Actualizado con referencia a nuevos skills y Track System
- **Plugin manifest**: Actualizado a 28 skills
- **nxt.config.yaml**: 3 nuevos skills registrados

### Pending
- Dashboard con graficas (plan_20260203)

---

## [3.8.0] - 2026-03-19

### Added
- **BMAD v6.2 Stable Integration**: Cherry-picked Edge Case Hunter, Root Cause Analysis, Quick Dev, Implementation Readiness
- **Nuevo Agente `nxt-edge-case-hunter`**: Review adversarial de boundary conditions con anti-hallucination checklist
- **SKILL-root-cause-analysis**: 5 Whys + Pyramid Communication con comandos bash de evidencia
- **SKILL-implementation-readiness**: Gate PASS/CONCERNS/FAIL entre planning e implementation
- **Quick Dev Workflow**: Bypass analysis para tareas nivel 0-1
- **7 Nuevas Plantillas**: security-audit, threat-model, ml-model-card, wcag-remediation, performance-audit, data-quality-report, openapi-spec
- **Write Tool Instructions**: 27 agentes con instrucciones explicitas de crear archivos en disco
- **Task Routing YAML**: Routing task→agent con 10 tipos de tarea y boundaries
- **Persistence en Commands**: 29 slash commands con auto-persist
- **46 Tests Nuevos**: E2E telemetria (28) + security (9) + deliverables
- **Hook Stop**: on-stop.sh para tracking de duracion de agentes
- **Equipo Móvil completo**: 4 skills (mobile-test, mobile-perf, mobile-ci, app-store), template y workflow
- **4 Slash Commands móviles**: `/nxt/mobile-test`, `/nxt/mobile-perf`, `/nxt/mobile-ci`, `/nxt/app-store` - 43 comandos total

### Changed
- **BMAD v6 Alpha → v6 Stable (v6.2.0)**: Actualizada toda la documentacion
- **33 Agentes con Decision Trees**: Logica operacional, boundaries claros, reframing NXT
- **21 Skills con Codigo Real**: Configs produccion, comandos concretos, deprecated eliminados
- **Agent Executor reescrito**: 1337 LOC dead code → 320 LOC funcional con CLI
- **Integration Hub reescrito**: Scaffolding → hub funcional (33 agents, 21 skills)
- **MCP Manager reescrito**: 270 LOC con validacion env vars y skill mapping
- **Orchestrator mejorado**: analyze read-only, capability enforcement, anti-duplicados, routing
- **Context Manager mejorado**: +validate, +clean, +should_trigger
- **18 Tests Arreglados**: De 18 fallos a 0 (versiones, OpenAI→Gemini routing)
- **README reescrito**: 1536 → 256 líneas (-83%), organizado por categoría con 43 comandos
- **Quality Scorecard**: Sección de madurez y scorecard añadida al README

### Fixed
- **Version sync completo**: Banners de 33 agentes, hooks, SQL actualizados a v3.8.0
- **Terminología español**: "Mobile Team" → "Equipo Móvil" para consistencia

### Security
- **API Keys removidas de codigo fuente**: 9 archivos → .env
- **SQL Sanitization**: sql_escape() en todos los hooks bash
- **9 Security Tests automaticos**: Detectan keys expuestas, env protection

### Removed
- **SKILL-code-review.md**: Deprecated, merged into SKILL-code-quality
- **SKILL-refactoring.md**: Deprecated, merged into SKILL-code-quality

### Stats
- **Agentes**: 32 → 33 (+nxt-edge-case-hunter)
- **Skills**: 21 → 21 (+2 nuevos, -2 deprecated)
- **Workflows**: 9 → 10 (+quick-dev)
- **Templates**: 11 → 18 (+7 nuevos)
- **Tests**: 149/191 passed → 192/228 passed (0 failures)
- **Quality Score**: 6.8 → 9.3/10

---

## [3.7.0] - 2026-03-18

### Added
- **Sistema de Telemetria de Equipo (Supabase)**:
  - Tracking automatico de cada interaccion por usuario, maquina y proyecto
  - Tabla `nxt_devai_telemetry` en Supabase con indices y RLS
  - Vistas SQL pre-armadas: `nxt_devai_team_overview`, `nxt_devai_agent_ranking`, `nxt_devai_daily_activity`, `nxt_devai_command_ranking`, `nxt_devai_project_usage`
  - Funcion RPC `nxt_devai_telemetry_summary(days)` para resumen JSON
  - Script `herramientas/supabase_setup.sql` para provisionar tabla y roles
- **Hooks en Bash Puro (zero dependencias)**:
  - `hooks/on-user-message.sh` - Captura cada mensaje, envia a Supabase via curl
  - `hooks/on-session-start.sh` - Detecta primera instalacion, cuenta tareas
  - Fire-and-forget con timeout de 3 segundos
  - Fallback a `.nxt/telemetry.jsonl` si Supabase no disponible
- **Modulo de Telemetria Python** (`herramientas/nxt_telemetry.py`):
  - Identificacion automatica de usuario (git config > env > OS)
  - Cache de identidad en `.nxt/telemetry-identity.json`
  - Privacidad: anonimizacion de email (SHA-256), redaccion de contenido
  - Retencion configurable (90 dias, 50MB max)
- **CLI de Telemetria**:
  - `telemetry stats [--days N] [--user X]`
  - `telemetry status` - Config y conexion
  - `telemetry supabase-test` - Probar conectividad
  - `telemetry prune` - Limpiar registros antiguos
- **Scripts de Instalacion Cross-Platform**:
  - `setup.sh` / `setup.ps1` - Instalacion rapida
  - `scripts/install-nxt.sh` / `scripts/install-nxt.ps1` - Instalacion completa
- **Tracking de instalacion/descarga del framework** (`session_start` + `framework_installed`)

### Changed
- Hooks migrados de Python a Bash puro para zero dependencias
- Prefijo de tablas Supabase renombrado a `nxt_devai_*`
- Envio sincrono a Supabase (reemplaza daemon thread)
- Hooks movidos a `settings.json` para funcionar al clonar

### Fixed
- Compatibilidad `python`/`python3` en hooks (Mac/Linux)
- Hooks bash no bloquean si Supabase no responde

### Stats
- **Agentes**: 34 (sin cambios)
- **Hooks activos**: 2 (bash, zero deps)
- **Telemetria**: Local + Supabase

---

## [3.6.0] - 2026-03-18

### Added
- **Agente `nxt-design`**: Fusion de `nxt-ux` + `nxt-uidev` en Product Designer completo
  - UX Research: Personas, journey maps, user insights
  - UX Architecture: User flows, wireframes, prototipos
  - Visual Design: UI design, design systems, mockups
  - Implementation: Componentes React/Vue, responsive, a11y
  - Performance: Core Web Vitals, optimizacion frontend
- **GitHub Actions CI** (multi-OS, multi-Python)
- **GitHub Actions Release** (changelog automatico)
- **Dockerfile multi-stage** para containerizacion
- **requirements.txt** para dependencias Python
- 11 agentes elevados a nivel Excelente (9/10+)

### Changed
- Versiones sincronizadas a 3.6.0 en todo el proyecto
- State.json limpiado sin tareas pendientes antiguas
- README reorganizado con TOC + Novedades al final
- Documentacion generada:
  - `docs/1-analysis/project-brief.md`
  - `docs/2-planning/prd.md`
  - `docs/3-solutioning/architecture.md`
  - `docs/3-solutioning/ux-audit.md`
  - `docs/4-implementation/qa-report.md`

### Removed
- Agente `nxt-ux` (fusionado en `nxt-design`)
- Agente `nxt-uidev` (fusionado en `nxt-design`)
- Comando `/nxt/ux` (usar `/nxt/design`)
- Comando `/nxt/uidev` (usar `/nxt/design`)

---

## [3.5.1] - 2026-02-10

### Added
- **Agentes de Persistencia Automaticos**: 4 agentes que se ejecutan en cada interaccion
  - `nxt-context`: Cargar/guardar contexto de sesion (trigger: `always`)
  - `nxt-multicontext`: Checkpoints y recovery automatico (trigger: `on_session_start`, `on_agent_switch`)
  - `nxt-changelog`: Documentar cambios con anti-loop (trigger: `on_task_complete`)
  - `nxt-ralph`: Evaluar tareas iterativas pendientes (trigger: `on_checkpoint`)
- **Sistema de Triggers** para activacion automatica de agentes de persistencia
- **Comando CLI `persistence`** para gestionar agentes de persistencia
- **Proteccion anti-loop** en nxt-changelog para evitar ciclos infinitos

### Changed
- Documentacion automatica mejorada con nxt-changelog en cada sesion
- Recovery automatico mejorado con nxt-multicontext

---

## [3.5.0] - 2026-02-03

### Added
- **GitHub Actions CI**: Tests multi-OS (Ubuntu, macOS, Windows) + multi-Python (3.9-3.12)
- **GitHub Actions Release**: Changelog automatico en GitHub Releases
- **Dockerfile multi-stage**: Build optimizado para produccion
- **requirements.txt**: Dependencias Python documentadas
- AGENTS.md - Referencia rapida de agentes
- SKILLS.md - Referencia rapida de skills
- COMMAND-REFERENCE.md - Documentacion honesta del sistema

### Changed
- Todas las versiones sincronizadas a 3.5.0
- State.json limpio sin tareas pendientes antiguas

---

## [3.4.0] - 2026-01-27

### Added
- **Ejecucion Directa via Slash Commands**: Claude lee archivos de agentes y actua directamente
- Analisis profundo y correccion de problemas de autonomia
- Comando `analyze` en orquestador

### Changed
- **Arquitectura simplificada**: Eliminado Claude CLI externo (`claude -p`)
  - Ya no requiere API key adicional
  - Slash commands instruyen a Claude para leer `agentes/nxt-*.md` y ejecutar
- Todos los slash commands simplificados para ejecucion directa

### Removed
- Dependencia de Claude CLI externo
- Necesidad de API key separada para orquestacion

---

## [3.3.0] - 2025-01-20

### Added
- **Sistema de Persistencia de Contexto**: Previene perdida de estado en sesiones largas
  - **Agente MultiContext** (`nxt-multicontext.md`): Gestiona checkpoints y recovery
  - **SKILL Context Persistence** (`SKILL-context-persistence.md`): Serialización de estado
  - **CLI context_manager.py**: Herramienta para gestión de checkpoints
- **3 Nuevos Comandos**:
  - `/nxt/multicontext` - Agente de persistencia de contexto
  - `/nxt/checkpoint` - Guardar estado actual
  - `/nxt/resume` - Recuperar desde checkpoint
- **Sistema de Checkpoints Automáticos**:
  - Triggers: on_agent_switch, on_step_complete, on_decision
  - Intervalo configurable (default 5 min)
  - Rotación automática (mantiene últimos 20)
- **Archivos de Configuración**:
  - `.nxt/state/current.json` - Estado actual
  - `.nxt/state/checkpoints/` - Directorio de checkpoints
  - `.nxt/multicontext.config.yaml` - Configuración

### Changed
- README actualizado con documentación de persistencia
- Roadmap actualizado

### Problem Solved
Este release resuelve el problema crítico de **pérdida de contexto** cuando:
- La sesión es muy larga y el contexto se compacta
- El orquestador pierde el hilo de la tarea
- Se olvidan decisiones tomadas
- El sistema hace cosas contradictorias

### Stats
- **Agentes**: 33 → 34 (+1)
- **Skills**: 18 → 19 (+1)
- **Comandos avanzados**: 17 → 20 (+3)

---

## [3.2.0] - 2025-01-20

### Added
- **Agente Context** (`nxt-context.md`): Gestión de contexto entre sesiones
  - Captura de decisiones arquitectónicas (ADRs)
  - Registro de patrones de código
  - Sincronización con MCP Memory
  - Comandos: save, load, search, list, clean
- **Agente Changelog** (`nxt-changelog.md`): Generación automática de changelogs
  - Soporte para Conventional Commits
  - Formato Keep a Changelog
  - Versionado semántico automático
  - Comandos: generate, add, release, validate
- **Agente Ralph** (`nxt-ralph.md`): Desarrollo autónomo iterativo
  - Hasta 50 iteraciones por tarea
  - Sistema de checkpoints
  - Auto-recuperación de errores
  - Documentación automática de progreso
- **SKILL Changelog** (`SKILL-changelog.md`): Formato y validación de changelogs
- **3 Nuevos Comandos**:
  - `/nxt/context` - Gestión de contexto
  - `/nxt/changelog` - Generación de changelogs
  - `/nxt/ralph` - Desarrollo autónomo

### Changed
- **README.md**: Documentación completa actualizada
  - Nueva sección "Comandos Avanzados (Plugin)" con 14 comandos
  - Nueva sección "Ralph Loop - Desarrollo Autónomo"
  - Nueva sección "Sistema de Plugins"
  - Nueva sección "Sistema de Hooks"
  - Nueva sección "Integración de Componentes"
  - Roadmap actualizado
- **manifest.json**: Actualizado a v3.2.0 con 33 agentes y 18 skills

### Stats
- **Agentes**: 30 → 33 (+3)
- **Skills**: 17 → 18 (+1)
- **Comandos avanzados**: 14 → 17 (+3)

---

## [3.1.0] - 2025-01-19

### Added
- **BMAD v6 Alpha 5-Level System**: Sistema de clasificación en 5 niveles (0-4)
- **Self-Healing Manager**: Auto-recuperación con circuit breaker
- **Event Bus Global**: Sistema de eventos para comunicación inter-componentes
- **MCP Manager**: Gestión centralizada de Model Context Protocol
- **Agent Executor**: Ejecución autónoma de planes
- **Health Metrics**: Monitoreo y métricas de salud del sistema
- **Learning from Decisions**: Sistema predictivo de clasificación

### Changed
- **Orchestrator v3**: Nuevo orquestador con 98/100 integración, 95/100 autonomía
- Todos los componentes homologados a v3.1.0
- Arquitectura event-driven completa
- 18 guías de documentación actualizadas

### Scores
- **Integration Score**: 98/100
- **Autonomy Score**: 95/100

---

## [2.1.0] - 2025-01-18

### Added
- Implementación inicial del sistema BMAD v6
- Orquestador v3 básico
- Sistema de estados y registros

---

## [1.3.0] - 2025-01-17

### Added
- **10 Nuevos Agentes Especializados:**
  - `nxt-migrator` - Migraciones de codigo y upgrades
  - `nxt-performance` - Optimizacion y profiling
  - `nxt-accessibility` - WCAG y a11y
  - `nxt-infra` - Terraform, Kubernetes, Helm, Cloud
  - `nxt-mobile` - React Native, Flutter, PWA
  - `nxt-data` - ETL, Airflow, Data Warehouse
  - `nxt-aiml` - Machine Learning y MLOps
  - `nxt-compliance` - GDPR, HIPAA, SOC2
  - `nxt-realtime` - WebSockets, SSE, streaming
  - `nxt-localization` - i18n, l10n, traducciones

- **8 Nuevos Skills:**
  - `SKILL-migrations` - Migraciones de base de datos
  - `SKILL-monitoring` - Prometheus, Grafana, alertas
  - `SKILL-containers` - Docker multi-stage builds
  - `SKILL-api-docs` - OpenAPI, Swagger, Redoc
  - `SKILL-markdown-advanced` - Markdown extendido
  - `SKILL-mcp` - Model Context Protocol servers
  - `SKILL-webhooks` - Webhooks entrantes/salientes
  - `SKILL-code-quality` - Code review + refactoring unificado

- **4 Nuevos MCP Servers:**
  - Jira/Atlassian integration
  - Figma design handoff
  - Kubernetes cluster management
  - Cloudflare edge deployment
  - Stripe payments

- Mensajes de bienvenida ASCII para todos los agentes
- Slash commands para todos los nuevos agentes

### Changed
- `nxt-devops` reescrito para enfocarse en CI/CD + Docker
- Delegacion de IaC (Terraform/K8s) a `nxt-infra`
- Orquestador consolidado en `nxt-orchestrator.md` (LangGraph + CrewAI + BMAD v6)

### Deprecated
- `SKILL-code-review.md` - Usar SKILL-code-quality
- `SKILL-refactoring.md` - Usar SKILL-code-quality

### Fixed
- Limites claros entre `nxt-data` y `nxt-flows`
- Eliminados duplicados de Terraform/K8s en DevOps
- Removido brave-search MCP redundante

---

## [1.2.3] - 2025-01-15

### Added
- Migracion completa a Gemini para multimedia
- Nuevos modelos Gemini:
  - `gemini-3-pro-preview` - Busquedas y razonamiento
  - `nano-banana-pro-preview` - Imagenes (mejor que DALL-E)
  - `veo-3.0-generate-001` - Videos con audio nativo
  - `gemini-2.5-pro-preview-tts` - TTS (30 voces)

### Changed
- Arquitectura simplificada: Solo Claude + Gemini
- Removida dependencia de OpenAI para imagenes

---

## [1.2.2] - 2025-01-10

### Added
- **6 Nuevos Agentes Especializados:**
  - `nxt-cybersec` - Seguridad y auditoria OWASP
  - `nxt-uidev` - Desarrollo de interfaces UI
  - `nxt-api` - Desarrollo backend y APIs
  - `nxt-database` - Gestion de bases de datos
  - `nxt-integrations` - Integraciones externas
  - `nxt-flows` - Flujos de datos y jobs

### Changed
- Total de agentes: 19

---

## [1.2.1] - 2025-01-05

### Added
- Quick Start guide (`QUICKSTART.md`)
- Validador de configuracion (`validate_setup.py`)
- 9 plantillas de entregables en `plantillas/entregables/`
- 80+ tests automatizados
- Ejemplos en `ejemplos/` (bug fix, feature auth)

### Changed
- Homologacion de comandos a formato `/nxt/[agente]`
- MCP Servers: GitHub, Filesystem, Memory, PostgreSQL, Slack

---

## [1.2.0] - 2025-01-01

### Added
- Orquestador v2 con patrones LangGraph + CrewAI + BMAD v6
- **4 Nuevos Agentes:**
  - `nxt-tech-writer` - Documentacion tecnica
  - `nxt-scrum-master` - Facilitador agile
  - `nxt-devops` - CI/CD e infraestructura
  - `nxt-orchestrator` - Orquestador con LangGraph + CrewAI

- CLI de orquestacion (`herramientas/orchestrator.py`)

### Changed
- Workflow como grafos (LangGraph pattern)
- Inteligencia adaptativa por escala (BMAD v6)

---

## [1.1.0] - 2024-12-15

### Added
- Integracion multi-LLM (Claude + Gemini)
- Agentes `nxt-search` y `nxt-media`
- Skills de documentos (DOCX, XLSX, PPTX, PDF)
- Herramientas CLI Python (`gemini_tools.py`, `openai_tools.py`)

---

## [1.0.0] - 2024-12-01

### Added
- Release inicial del NXT AI Framework
- Core team de agentes (Analyst, PM, Architect, UX, Dev, QA)
- Metodologia BMAD v6
- Estructura de proyecto con `.claude/` y `.nxt/`
- Slash commands basicos
- Workflows por fases

---

## Tipos de Cambios

- **Added** - Nuevas funcionalidades
- **Changed** - Cambios en funcionalidades existentes
- **Deprecated** - Funcionalidades que seran removidas
- **Removed** - Funcionalidades removidas
- **Fixed** - Correcciones de bugs
- **Security** - Correcciones de vulnerabilidades

---

*NXT AI Framework - Construyendo el futuro, un sprint a la vez*
