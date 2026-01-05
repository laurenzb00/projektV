#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."

sudo apt update
sudo apt install -y chromium-browser

sudo cp systemd/viewer-kiosk.service /etc/systemd/system/viewer-kiosk.service
sudo systemctl daemon-reload
sudo systemctl enable --now viewer-kiosk.service

echo "Viewer kiosk installed. Reboot recommended: sudo reboot"
