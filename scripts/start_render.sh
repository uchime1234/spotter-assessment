#!/usr/bin/env bash
set -eu

if [ "${SPOTTER_DEPLOY_SYNTHETIC:-0}" = "1" ]; then
  python -m scripts.demo_provider &
  provider=$!
  trap 'kill "$provider" 2>/dev/null || true' EXIT
  gunicorn config.wsgi:application --bind "0.0.0.0:${PORT:?PORT is required}" &
  server=$!
  trap 'kill "$server" 2>/dev/null || true' TERM INT
  wait "$server"
else
  exec gunicorn config.wsgi:application --bind "0.0.0.0:${PORT:?PORT is required}"
fi
