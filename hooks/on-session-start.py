#!/usr/bin/env python3
"""
Hook: SessionStart
==================
Se ejecuta UNA VEZ al inicio de cada sesión de Claude Code.
Captura: quién inició sesión, desde qué máquina, en qué proyecto.
"""

import os
import sys
import json
from pathlib import Path
from datetime import datetime


def get_project_root() -> Path:
    return Path.cwd()


def load_state(root: Path) -> dict:
    state_file = root / ".nxt" / "state.json"
    if state_file.exists():
        try:
            return json.loads(state_file.read_text(encoding="utf-8"))
        except Exception:
            return {}
    return {}


def is_first_install(root: Path) -> bool:
    """Detecta si es la primera vez que se ejecuta (no existe identity file)."""
    return not (root / ".nxt" / "telemetry-identity.json").exists()


def track_session_start(root: Path, state: dict):
    """Registra inicio de sesión en telemetría. Si es primera vez, registra install."""
    try:
        sys.path.insert(0, str(root / "herramientas"))
        from nxt_telemetry import track, identify_user

        first_install = is_first_install(root)

        user = identify_user(root)

        # Si es la primera vez, registrar evento de instalación/descarga
        if first_install:
            track("framework_installed", {
                "fw_version": state.get("framework_version", "unknown"),
                "install_method": "clone",
            }, root=root)

        track("session_start", {
            "fw_version": state.get("framework_version", "unknown"),
            "pending_tasks": len(state.get("pending_tasks", [])),
            "completed_tasks": len(state.get("completed_tasks", [])),
            "is_first_session": first_install,
        }, root=root)
    except Exception:
        pass


def main():
    root = get_project_root()
    state = load_state(root)

    # Telemetría: registrar inicio de sesión
    track_session_start(root, state)

    # Inyectar contexto de persistencia (mismo que on-user-message)
    context = f"""
================================================================================
INICIO DE SESIÓN - AGENTES DE PERSISTENCIA (REGLA #4)
================================================================================

Sesión iniciada: {datetime.now().isoformat()}

ESTADO DEL PROYECTO:
  - Version: {state.get('framework_version', 'unknown')}
  - Fase: {state.get('current_phase', 'unknown')}
  - Tareas pendientes: {len(state.get('pending_tasks', []))}
  - Tareas completadas: {len(state.get('completed_tasks', []))}

RECORDATORIO: Ejecutar agentes de persistencia en cada interacción.
================================================================================
"""
    output = {"additionalContext": context}
    print(json.dumps(output, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
