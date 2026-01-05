from __future__ import annotations
import os
from pathlib import Path

def env(key: str, default: str = "") -> str:
    return os.getenv(key, default)

DATA_DIR = Path(env("DATA_DIR", "/home/laurenz2/datenerfassung")).expanduser().resolve()
DB_FILE = env("DB_FILE", "energy.db")
DB_PATH = (DATA_DIR / DB_FILE).resolve()

HOST = env("HOST", "0.0.0.0")
PORT = int(env("PORT", "5000"))

FRONIUS_URL = env("FRONIUS_URL", "http://192.168.1.87/solar_api/v1/GetPowerFlowRealtimeData.fcgi")
BMK_URL = env("BMK_URL", "http://192.168.1.85/daqdata.cgi")

SPOTIFY_CACHE_PATH = env("SPOTIFY_CACHE_PATH", str(Path.home() / ".cache-spotify"))

CALENDAR_URLS = [u.strip() for u in env("CALENDAR_URLS", "").split(",") if u.strip()]
CALENDAR_TZ = env("CALENDAR_TZ", "Europe/Vienna")
