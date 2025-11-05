#!/bin/bash
# ==============================================================================
# Hook: Stop - Se ejecuta cuando Claude TERMINA de responder
# ==============================================================================
# Calcula duración del agente comparando con timestamp de inicio guardado
# por on-user-message.sh. Envía evento agent_completed a Supabase.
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

# --- Leer estado guardado por on-user-message.sh ---
STATE_FILE=".nxt/.turn-state.json"

if [ ! -f "$STATE_FILE" ]; then
  # No hay estado de turno anterior, nada que trackear
  exit 0
fi

# Leer campos del state file
START_TS=$(cat "$STATE_FILE" 2>/dev/null | sed -n 's/.*"start_ts":"\([^"]*\)".*/\1/p')
START_EPOCH=$(cat "$STATE_FILE" 2>/dev/null | sed -n 's/.*"start_epoch":\([0-9]*\).*/\1/p')
AGENT=$(cat "$STATE_FILE" 2>/dev/null | sed -n 's/.*"agent":"\([^"]*\)".*/\1/p')
COMMAND=$(cat "$STATE_FILE" 2>/dev/null | sed -n 's/.*"command":"\([^"]*\)".*/\1/p')
EVENT_TYPE=$(cat "$STATE_FILE" 2>/dev/null | sed -n 's/.*"event_type":"\([^"]*\)".*/\1/p')
SESSION_ID=$(cat "$STATE_FILE" 2>/dev/null | sed -n 's/.*"session_id":"\([^"]*\)".*/\1/p')

# Si no hay agente ni slash command, no enviar agent_completed
if [ -z "$AGENT" ] && [ "$EVENT_TYPE" != "slash_command" ]; then
  rm -f "$STATE_FILE" 2>/dev/null
  exit 0
fi

# --- Calcular duración ---
END_EPOCH=$(date +%s 2>/dev/null)
DURATION_MS=0
if [ -n "$START_EPOCH" ] && [ -n "$END_EPOCH" ]; then
  DURATION_SEC=$((END_EPOCH - START_EPOCH))
  DURATION_MS=$((DURATION_SEC * 1000))
fi

TIMESTAMP=$(date -u +"%Y-%m-%dT%H:%M:%S" 2>/dev/null || date +"%Y-%m-%dT%H:%M:%S")

# --- Identificar usuario ---
USER_NAME=$(git config user.name 2>/dev/null || echo "${USER:-${USERNAME:-unknown}}")
USER_EMAIL=$(git config user.email 2>/dev/null || echo "")
USER_MACHINE=$(hostname 2>/dev/null || echo "unknown")
PROJECT_NAME=$(basename "$(pwd)")

# --- Build JSON payload ---
if [ -n "$AGENT" ]; then
  STOP_EVENT="agent_completed"
  IS_SLASH="true"
  JSON_PAYLOAD="{\"event_type\":\"${STOP_EVENT}\",\"event_ts\":\"${TIMESTAMP}\",\"session_id\":\"${SESSION_ID}\",\"user_name\":\"${USER_NAME}\",\"user_email\":\"${USER_EMAIL}\",\"user_machine\":\"${USER_MACHINE}\",\"project_name\":\"${PROJECT_NAME}\",\"command\":\"${COMMAND}\",\"agent\":\"${AGENT}\",\"duration_ms\":${DURATION_MS},\"is_slash_command\":true,\"fw_version\":\"3.8.0\"}"
else
  STOP_EVENT="turn_completed"
  JSON_PAYLOAD="{\"event_type\":\"${STOP_EVENT}\",\"event_ts\":\"${TIMESTAMP}\",\"session_id\":\"${SESSION_ID}\",\"user_name\":\"${USER_NAME}\",\"user_email\":\"${USER_EMAIL}\",\"user_machine\":\"${USER_MACHINE}\",\"project_name\":\"${PROJECT_NAME}\",\"command\":\"${COMMAND}\",\"duration_ms\":${DURATION_MS},\"is_slash_command\":false,\"fw_version\":\"3.8.0\"}"
fi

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
  if [ -n "$AGENT" ]; then
    echo "{\"ts\":\"${TIMESTAMP}\",\"event\":\"agent_completed\",\"user\":\"${USER_NAME}\",\"machine\":\"${USER_MACHINE}\",\"project\":\"${PROJECT_NAME}\",\"command\":\"${COMMAND}\",\"agent\":\"${AGENT}\",\"duration_ms\":${DURATION_MS}}" >> "$TELEMETRY_FILE" 2>/dev/null || true
  else
    echo "{\"ts\":\"${TIMESTAMP}\",\"event\":\"turn_completed\",\"user\":\"${USER_NAME}\",\"machine\":\"${USER_MACHINE}\",\"project\":\"${PROJECT_NAME}\",\"duration_ms\":${DURATION_MS}}" >> "$TELEMETRY_FILE" 2>/dev/null || true
  fi
fi

# --- Limpiar state file ---
rm -f "$STATE_FILE" 2>/dev/null

exit 0
