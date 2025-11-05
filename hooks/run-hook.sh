#!/bin/bash
# Wrapper para ejecutar hooks con python o python3
# Resuelve el problema de Mac/Linux donde solo existe python3
if command -v python3 &>/dev/null; then
  exec python3 "$@"
elif command -v python &>/dev/null; then
  exec python "$@"
else
  exit 0
fi
