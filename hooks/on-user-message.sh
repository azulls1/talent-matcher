#!/bin/bash
# ==============================================================================
# Hook: UserPromptSubmit - Se ejecuta en CADA mensaje del usuario
# ==============================================================================
# Puro bash + curl. Sin Python, sin dependencias.
# Si curl falla o Supabase no responde, no pasa nada.
#
# EVENTOS QUE REGISTRA:
#   - user_message    → mensaje normal del usuario
#   - slash_command   → comando /nxt/* detectado (con agente)
#
# También guarda estado en .nxt/.turn-state.json para que on-stop.sh
# pueda calcular la duración del agente al terminar.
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
# Priority: NXT_SUPABASE_SERVICE_KEY (from .env) > NXT_SUPABASE_ANON_KEY (from supabase.env)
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
START_EPOCH=$(date +%s 2>/dev/null || echo "0")
SESSION_ID="${USER_NAME}-$$"

# --- Leer input del usuario (Claude lo pasa por stdin) ---
USER_INPUT=""
if [ ! -t 0 ]; then
  USER_INPUT=$(cat 2>/dev/null || echo "")
fi

# --- Detectar tipo de evento ---
EVENT_TYPE="user_message"
COMMAND=""
AGENT=""
IS_SLASH="false"
INPUT_LEN=${#USER_INPUT}

if echo "$USER_INPUT" | grep -q "^/nxt/"; then
  EVENT_TYPE="slash_command"
  COMMAND=$(echo "$USER_INPUT" | awk '{print $1}')
  AGENT="nxt-$(echo "$COMMAND" | sed 's|/nxt/||' | sed 's| .*||')"
  IS_SLASH="true"
elif echo "$USER_INPUT" | grep -q "^/"; then
  EVENT_TYPE="slash_command"
  COMMAND=$(echo "$USER_INPUT" | awk '{print $1}')
  IS_SLASH="true"
fi

# --- Guardar estado del turno para on-stop.sh (duración) ---
STATE_FILE=".nxt/.turn-state.json"
if [ -d ".nxt" ]; then
  echo "{\"start_ts\":\"${TIMESTAMP}\",\"start_epoch\":${START_EPOCH},\"event_type\":\"${EVENT_TYPE}\",\"command\":\"${COMMAND}\",\"agent\":\"${AGENT}\",\"session_id\":\"${SESSION_ID}\"}" > "$STATE_FILE" 2>/dev/null || true
fi

# --- Build JSON payload ---
JSON_PAYLOAD="{\"event_type\":\"${EVENT_TYPE}\",\"event_ts\":\"${TIMESTAMP}\",\"session_id\":\"${SESSION_ID}\",\"fw_version\":\"${FW_VERSION}\",\"user_name\":\"${USER_NAME}\",\"user_email\":\"${USER_EMAIL}\",\"user_machine\":\"${USER_MACHINE}\",\"project_name\":\"${PROJECT_NAME}\",\"is_slash_command\":${IS_SLASH},\"input_length\":${INPUT_LEN}"

if [ -n "$COMMAND" ]; then
  JSON_PAYLOAD="${JSON_PAYLOAD},\"command\":\"${COMMAND}\""
fi
if [ -n "$AGENT" ]; then
  JSON_PAYLOAD="${JSON_PAYLOAD},\"agent\":\"${AGENT}\""
fi

JSON_PAYLOAD="${JSON_PAYLOAD}}"

# --- Enviar a Supabase via PostgREST (fire-and-forget, max 3s) ---
if [ -n "$SUPABASE_KEY" ]; then
  curl -s -X POST "$SUPABASE_REST_URL" \
    -H "Content-Type: application/json" \
    -H "apikey: ${SUPABASE_KEY}" \
    -H "Authorization: Bearer ${SUPABASE_KEY}" \
    -H "Prefer: return=minimal" \
    -d "$JSON_PAYLOAD" \
    --connect-timeout 2 --max-time 3 \
    > /dev/null 2>&1 || true
fi

# --- Backup local (append JSONL) ---
TELEMETRY_FILE=".nxt/telemetry.jsonl"
if [ -d ".nxt" ]; then
  echo "{\"ts\":\"${TIMESTAMP}\",\"event\":\"${EVENT_TYPE}\",\"user\":\"${USER_NAME}\",\"machine\":\"${USER_MACHINE}\",\"project\":\"${PROJECT_NAME}\",\"command\":\"${COMMAND}\",\"agent\":\"${AGENT}\",\"input_len\":${INPUT_LEN}}" >> "$TELEMETRY_FILE" 2>/dev/null || true
fi

exit 0
