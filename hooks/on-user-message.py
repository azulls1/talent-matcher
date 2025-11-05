#!/usr/bin/env python3
"""
Hook: UserPromptSubmit
======================
Este hook se ejecuta AUTOMATICAMENTE cada vez que el usuario envia un mensaje.

Segun la documentacion oficial de Claude Code:
"For UserPromptSubmit and SessionStart hooks, anything you write to stdout
is added to Claude's context."

El output de este hook se INYECTA en el contexto de Claude, NO es solo feedback.
"""

import os
import sys
import json
import html
from pathlib import Path
from datetime import datetime


def get_project_root() -> Path:
    """Obtiene la raiz del proyecto."""
    return Path.cwd()


def load_state(root: Path) -> dict:
    """Carga el estado actual del proyecto."""
    state_file = root / ".nxt" / "state.json"
    if state_file.exists():
        try:
            return json.loads(state_file.read_text(encoding="utf-8"))
        except:
            return {}
    return {}


def _sanitize_for_context(value: str, max_length: int = 200) -> str:
    """Sanitize a value before injecting into context. HTML-escape and length-limit."""
    if not isinstance(value, str):
        value = str(value)
    value = html.escape(value)
    value = value.replace('\x00', '')
    if len(value) > max_length:
        value = value[:max_length] + "..."
    return value


def get_persistence_context(root: Path) -> str:
    """
    Genera el contexto de persistencia que Claude vera.
    Values from state.json are sanitized before injection.
    """
    state = load_state(root)

    # Sanitize values extracted from state before injecting into context
    fw_version = _sanitize_for_context(state.get('framework_version', 'unknown'), 50)
    current_phase = _sanitize_for_context(state.get('current_phase', 'unknown'), 100)
    pending_count = len(state.get('pending_tasks', []))
    completed_count = len(state.get('completed_tasks', []))

    context = f"""
================================================================================
RECORDATORIO AUTOMATICO: AGENTES DE PERSISTENCIA (REGLA #4)
================================================================================

Segun CLAUDE.md REGLA #4, en CADA interaccion DEBES:

PASO 0 (ANTES de procesar la tarea):
  1. Verificar .nxt/state.json - contexto previo
  2. Cargar decisiones y patrones de agentes/nxt-context.md
  3. Verificar checkpoints en agentes/nxt-multicontext.md

PASO FINAL (DESPUES de completar la tarea):
  1. Actualizar .nxt/state.json con nuevo contexto
  2. Documentar cambios significativos (agentes/nxt-changelog.md)
  3. Crear checkpoint si hubo cambios importantes (agentes/nxt-multicontext.md)

AGENTES DE PERSISTENCIA ACTIVOS:
  - nxt-context: Contexto entre sesiones
  - nxt-multicontext: Checkpoints y recovery
  - nxt-changelog: Documentacion automatica
  - nxt-ralph: Desarrollo autonomo iterativo

ESTADO ACTUAL DEL PROYECTO:
  - Version: {fw_version}
  - Fase: {current_phase}
  - Tareas pendientes: {pending_count}
  - Tareas completadas: {completed_count}

================================================================================
"""
    return context


def log_hook_execution(root: Path):
    """Registra la ejecucion del hook."""
    log_file = root / ".nxt" / "hook-executions.log"
    log_file.parent.mkdir(parents=True, exist_ok=True)

    log_entry = f"{datetime.now().isoformat()} - UserPromptSubmit hook executed\n"

    with open(log_file, "a", encoding="utf-8") as f:
        f.write(log_entry)


def detect_command(user_input: str) -> dict:
    """Detecta slash commands y comandos del framework en el input del usuario."""
    info = {"command": None, "is_slash_command": False, "target_agent": None}
    if not user_input:
        return info

    text = user_input.strip()

    # Detectar /nxt/ commands
    if text.startswith("/nxt/"):
        info["is_slash_command"] = True
        parts = text.split(maxsplit=1)
        info["command"] = parts[0]
        # Extraer agente: /nxt/dev -> nxt-dev
        agent_part = parts[0].replace("/nxt/", "")
        if agent_part:
            info["target_agent"] = f"nxt-{agent_part}"

    # Detectar otros slash commands conocidos
    elif text.startswith("/"):
        info["is_slash_command"] = True
        info["command"] = text.split(maxsplit=1)[0]

    # Detectar keywords de python CLI
    elif "nxt_orchestrator" in text or "orchestrator.py" in text:
        info["command"] = "python_cli"

    return info


def read_user_input() -> str:
    """Lee el input del usuario desde stdin (Claude Code lo pasa al hook)."""
    try:
        if not sys.stdin.isatty():
            return sys.stdin.read().strip()
    except Exception:
        pass
    return ""


def track_telemetry(root: Path, state: dict, user_input: str = ""):
    """Registra evento de telemetría (fire-and-forget, nunca falla)."""
    try:
        sys.path.insert(0, str(root / "herramientas"))
        from nxt_telemetry import track

        ctx = state.get("current_context", {})
        cmd_info = detect_command(user_input)

        # Determinar tipo de evento
        event_type = "user_message"
        if cmd_info["is_slash_command"]:
            event_type = "slash_command"

        data = {
            "agent": cmd_info["target_agent"] or ctx.get("current_agent"),
            "phase": ctx.get("current_phase"),
            "task_scale": ctx.get("scale"),
            "command": cmd_info["command"],
            "is_slash_command": cmd_info["is_slash_command"],
        }

        # Longitud del input (métrica de engagement, sin el contenido)
        if user_input:
            data["input_length"] = len(user_input)

        track(event_type, data, root=root)
    except Exception:
        pass


def main():
    """
    Punto de entrada del hook.

    El output se inyecta AUTOMATICAMENTE en el contexto de Claude
    segun la documentacion oficial de Claude Code.
    """
    root = get_project_root()

    # Registrar ejecucion
    try:
        log_hook_execution(root)
    except:
        pass

    # Leer input del usuario (Claude Code pasa el texto por stdin)
    user_input = read_user_input()

    # Telemetría: registrar interacción con contexto completo
    state = load_state(root)
    track_telemetry(root, state, user_input)

    # Generar contexto
    context = get_persistence_context(root)

    # Opcion 1: Output como JSON con additionalContext (formato recomendado)
    output = {
        "additionalContext": context
    }

    # Imprimir JSON - Claude lo vera como contexto adicional
    print(json.dumps(output, ensure_ascii=False))

    return 0


if __name__ == "__main__":
    sys.exit(main())
