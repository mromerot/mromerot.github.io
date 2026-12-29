#!/usr/bin/env bash
# Regenera, compila e inyecta el script del sidebar. Uso: scripts/compilar.sh
set -euo pipefail
cd "$(dirname "$0")/.."
python3 scripts/construir.py
myst build --html
python3 scripts/inyectar_js.py
python3 scripts/cache_myst.py guardar
