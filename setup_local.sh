#!/bin/bash
set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
cd "${SCRIPT_DIR}"

python3 -m venv .venv
source .venv/bin/activate

python -m pip install --upgrade pip
python -m pip install -r requirements-local.txt

if command -v npm >/dev/null 2>&1; then
    npm --prefix integration install
    npm --prefix integration run build_css:local
    npm --prefix integration run build_js:local
fi

python src/manage.py migrate

mkdir -p uploads static

cat <<'EOF'

Setup termine.

Pour lancer le site :
  source .venv/bin/activate
  python src/manage.py runserver

Si tu modifies le front :
  npm --prefix integration run build_css:watch
  npm --prefix integration run build_js:watch
EOF
