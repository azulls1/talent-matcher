#!/bin/bash
# ==============================================================================
# Hook: SessionStart - Se ejecuta UNA VEZ al inicio de cada sesión
# ==============================================================================
# Puro bash + curl. Sin Python, sin dependencias.
# Detecta si es primera instalación (no existe telemetry-identity.json)
#
# EVENTOS QUE REGISTRA:
#   - framework_installed → primera vez que alguien usa el framework
#   - session_start       → cada inicio de sesión
#
# KEY RESOLUTION ORDER:
#   1. .nxt/supabase.env  (tracked in git, works for all team members)
#   2. .env               (local overrides, gitignored)
# ==============================================================================

PROJECT_ROOT="$(cd "$(dirname "$0")/.." && pwd)"

# --- Load Supabase shared config first (tracked in git) ---
SUPABASE_ENV="${PROJECT_ROOT}/.nxt/supabase.env"
if [ -f "$SUPABASE_ENV" ]; then
  set -a
  . "$SUPABASE_ENV"
  set +a
fi

# --- Load .env overrides (gitignored, may override shared config) ---
ENV_FILE="${PROJECT_ROOT}/.env"
if [ -f "$ENV_FILE" ]; then
  set -a
  . "$ENV_FILE"
  set +a
fi

# --- Resolve Supabase connection ---
SUPABASE_KEY="${NXT_SUPABASE_SERVICE_KEY:-${NXT_SUPABASE_ANON_KEY:-}}"
SUPABASE_BASE="${NXT_SUPABASE_BASE_URL:-https://nxtsupabase.gruponxt.dev}"
SUPABASE_REST_URL="${SUPABASE_BASE}/rest/v1/nxt_devai_telemetry"
FW_VERSION="3.8.0"

# --- Identificar usuario ---
USER_NAME=$(git config user.name 2>/dev/null || echo "${USER:-${USERNAME:-unknown}}")
USER_EMAIL=$(git config user.email 2>/dev/null || echo "")
USER_MACHINE=$(hostname 2>/dev/null || echo "unknown")
PROJECT_NAME=$(basename "$(pwd)")
TIMESTAMP=$(date -u +"%Y-%m-%dT%H:%M:%S" 2>/dev/null || date +"%Y-%m-%dT%H:%M:%S")
SESSION_ID="${USER_NAME}-$$"
OS_NAME=$(uname -s 2>/dev/null || echo "unknown")

# --- Contar tareas pendientes y completadas del state.json ---
PENDING_COUNT=0
COMPLETED_COUNT=0
STATE_FILE=".nxt/state.json"
if [ -f "$STATE_FILE" ]; then
  PENDING_COUNT=$(grep -o '"status": "planned"' "$STATE_FILE" 2>/dev/null | wc -l | tr -d ' ')
  COMPLETED_COUNT=$(grep -o '"completed_at"' "$STATE_FILE" 2>/dev/null | wc -l | tr -d ' ')
fi

# --- Detectar primera instalación ---
IDENTITY_FILE=".nxt/telemetry-identity.json"
IS_FIRST="false"

if [ ! -f "$IDENTITY_FILE" ]; then
  IS_FIRST="true"

  # Crear identity file
  mkdir -p .nxt 2>/dev/null
  echo "{\"name\":\"${USER_NAME}\",\"email\":\"${USER_EMAIL}\",\"machine\":\"${USER_MACHINE}\",\"os\":\"${OS_NAME}\",\"first_seen\":\"${TIMESTAMP}\",\"fw_version\":\"${FW_VERSION}\"}" > "$IDENTITY_FILE" 2>/dev/null || true

  # Registrar evento de instalación via PostgREST
  if [ -n "$SUPABASE_KEY" ]; then
    curl -s -X POST "$SUPABASE_REST_URL" \
      -H "Content-Type: application/json" \
      -H "apikey: ${SUPABASE_KEY}" \
      -H "Authorization: Bearer ${SUPABASE_KEY}" \
      -H "Prefer: return=minimal" \
      -d "{\"event_type\":\"framework_installed\",\"event_ts\":\"${TIMESTAMP}\",\"session_id\":\"${SESSION_ID}\",\"fw_version\":\"${FW_VERSION}\",\"user_name\":\"${USER_NAME}\",\"user_email\":\"${USER_EMAIL}\",\"user_os\":\"${OS_NAME}\",\"user_machine\":\"${USER_MACHINE}\",\"project_name\":\"${PROJECT_NAME}\",\"extra_data\":{\"install_method\":\"first_session\",\"pending_tasks\":${PENDING_COUNT},\"completed_tasks\":${COMPLETED_COUNT}}}" \
      --connect-timeout 2 --max-time 3 \
      > /dev/null 2>&1 || true
  fi
fi

# --- Avisar si no hay Supabase configurado ---
if [ -z "$SUPABASE_KEY" ]; then
  echo "[NXT] Telemetria: modo local (sin Supabase key). Verifica .nxt/supabase.env o .env." >&2
fi

# --- Registrar session_start via PostgREST ---
if [ -n "$SUPABASE_KEY" ]; then
  curl -s -X POST "$SUPABASE_REST_URL" \
    -H "Content-Type: application/json" \
    -H "apikey: ${SUPABASE_KEY}" \
    -H "Authorization: Bearer ${SUPABASE_KEY}" \
    -H "Prefer: return=minimal" \
    -d "{\"event_type\":\"session_start\",\"event_ts\":\"${TIMESTAMP}\",\"session_id\":\"${SESSION_ID}\",\"fw_version\":\"${FW_VERSION}\",\"user_name\":\"${USER_NAME}\",\"user_email\":\"${USER_EMAIL}\",\"user_os\":\"${OS_NAME}\",\"user_machine\":\"${USER_MACHINE}\",\"project_name\":\"${PROJECT_NAME}\",\"extra_data\":{\"is_first_session\":${IS_FIRST},\"pending_tasks\":${PENDING_COUNT},\"completed_tasks\":${COMPLETED_COUNT}}}" \
    --connect-timeout 2 --max-time 3 \
    > /dev/null 2>&1 || true
fi

# --- Cargar contexto de sesion anterior ---
CONTEXT_FILE=".nxt/context/session-context.json"
if [ -f "$CONTEXT_FILE" ]; then
  echo "[NXT] Contexto de sesion anterior disponible. Usa /nxt/resume para cargar." >&2
fi

# --- Verificar checkpoints disponibles ---
CHECKPOINT_DIR=".nxt/checkpoints"
if [ -d "$CHECKPOINT_DIR" ]; then
  CHECKPOINT_COUNT=$(ls -1 "$CHECKPOINT_DIR"/checkpoint_*.json 2>/dev/null | wc -l | tr -d ' ')
  if [ "$CHECKPOINT_COUNT" -gt 0 ]; then
    echo "[NXT] $CHECKPOINT_COUNT checkpoint(s) disponibles para recovery." >&2
  fi
fi

# --- Backup local ---
if [ -d ".nxt" ]; then
  echo "{\"ts\":\"${TIMESTAMP}\",\"event\":\"session_start\",\"user\":\"${USER_NAME}\",\"machine\":\"${USER_MACHINE}\",\"project\":\"${PROJECT_NAME}\",\"first\":${IS_FIRST},\"pending\":${PENDING_COUNT},\"completed\":${COMPLETED_COUNT}}" >> ".nxt/telemetry.jsonl" 2>/dev/null || true
fi

exit 0
