#!/bin/bash
set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
cd "${SCRIPT_DIR}"

if [ ! -f ".venv/bin/activate" ]; then
    echo "La venv locale n'existe pas encore. Lance d'abord ./setup_local.sh"
    exit 1
fi

source .venv/bin/activate
python src/manage.py runserver
