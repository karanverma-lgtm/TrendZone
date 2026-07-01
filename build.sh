#!/usr/bin/env bash
# Render runs this before starting the app.
set -o errexit

pip install -r requirements.txt

python manage.py collectstatic --no-input
python manage.py migrate
