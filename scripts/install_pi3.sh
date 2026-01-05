#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."

sudo apt update
sudo apt install -y python3 python3-pip python3-venv

python3 -m pip install --user -e .

if [ ! -f /home/laurenz2/Projekt/.env ]; then
  echo "ERROR: /home/laurenz2/Projekt/.env missing. Copy from .env.example and fill values."
  exit 1
fi

sudo cp systemd/energy-collector.service /etc/systemd/system/energy-collector.service
sudo cp systemd/energy-api.service /etc/systemd/system/energy-api.service

sudo systemctl daemon-reload
sudo systemctl enable --now energy-collector.service
sudo systemctl enable --now energy-api.service

echo "OK. Test:"
echo "  curl -s http://127.0.0.1:5000/api/health"
echo "  curl -s http://127.0.0.1:5000/api/latest"
echo "  curl -I http://127.0.0.1:5000/dashboard"
