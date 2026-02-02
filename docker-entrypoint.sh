#!/usr/bin/env sh
set -e

exec uvicorn warehouse.api.main:app --host 0.0.0.0 --port "${PORT:-5000}"
