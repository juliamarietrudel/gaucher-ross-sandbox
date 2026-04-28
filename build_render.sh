#!/bin/bash
set -euo pipefail

export DJANGO_SETTINGS_MODULE="${DJANGO_SETTINGS_MODULE:-gaucher_ross_avocats.config.render}"

python -m pip install --upgrade pip
python -m pip install -r requirements-render.txt

npm --prefix integration install
npm --prefix integration run build_css
npm --prefix integration run build_js

python src/manage.py collectstatic --noinput
python src/manage.py migrate --noinput
