#!/usr/bin/env bash
set -e

cd "$(dirname "$0")/.."

echo "==> Checking local configuration..."
if [ ! -f .env ]; then
  cp .env.example .env
  echo "Created .env from .env.example (remember to add your API keys)."
else
  echo ".env already exists, keeping your settings."
fi

mkdir -p data

echo ""
echo "==> Starting Ricky's Home Dashboard on port 8080..."
echo "    On this Pi:  http://localhost:8080/homepage/"
echo "    On phone:    http://$(hostname -I | awk '{print $1}'):8080/homepage/"
echo "    Press Ctrl+C to stop."
echo ""

python3 -m http.server 8080
