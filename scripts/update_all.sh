#!/usr/bin/env bash
set -euo pipefail
git pull
sudo systemctl restart energy-collector.service 2>/dev/null || true
sudo systemctl restart energy-api.service 2>/dev/null || true
sudo systemctl restart viewer-kiosk.service 2>/dev/null || true
echo "Done."
