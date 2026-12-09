#!/bin/sh
set -e
cd /app/genzpilots
python manage.py migrate --noinput
python manage.py load_questions --if-current
exec waitress-serve --listen="0.0.0.0:${PORT:-8000}" genzpilots.wsgi:application
