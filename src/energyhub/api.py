from __future__ import annotations
import sqlite3
from typing import Optional
from flask import Flask, jsonify, request

from . import config
from .db import connect
from .dashboard import dashboard_html

from .integrations import spotify as spotify_mod
from .integrations import tado as tado_mod
from .integrations import hue as hue_mod
from .integrations.systeminfo import get as system_get
from .integrations.calendar_mod import month_events

app = Flask(__name__)
_conn: Optional[sqlite3.Connection] = None

def _db() -> sqlite3.Connection:
    global _conn
    if _conn is None:
        _conn = connect(config.DB_PATH)
    return _conn

@app.get("/api/health")
def health():
    return jsonify(status="ok", data_dir=str(config.DATA_DIR), db=str(config.DB_PATH), db_exists=config.DB_PATH.exists())

@app.get("/api/latest")
def latest():
    c = _db()
    f = c.execute("SELECT * FROM fronius ORDER BY ts DESC LIMIT 1").fetchone()
    b = c.execute("SELECT * FROM bmk ORDER BY ts DESC LIMIT 1").fetchone()
    return jsonify(fronius=dict(f) if f else None, bmk=dict(b) if b else None)

@app.get("/dashboard")
def dashboard():
    return dashboard_html()

# Spotify
@app.get("/api/spotify/status")
def spotify_status():
    try:
        return jsonify(spotify_mod.status())
    except Exception as e:
        return jsonify(ok=False, error=str(e))

@app.post("/api/spotify/playpause")
def spotify_playpause():
    try:
        return jsonify(spotify_mod.playpause())
    except Exception as e:
        return jsonify(ok=False, error=str(e))

@app.post("/api/spotify/next")
def spotify_next():
    try:
        return jsonify(spotify_mod.next_track())
    except Exception as e:
        return jsonify(ok=False, error=str(e))

@app.post("/api/spotify/prev")
def spotify_prev():
    try:
        return jsonify(spotify_mod.prev_track())
    except Exception as e:
        return jsonify(ok=False, error=str(e))

@app.post("/api/spotify/volume")
def spotify_volume():
    try:
        vol = int((request.json or {}).get("volume", 50))
        return jsonify(spotify_mod.set_volume(vol))
    except Exception as e:
        return jsonify(ok=False, error=str(e))

@app.get("/api/spotify/search")
def spotify_search():
    try:
        q = request.args.get("q", "").strip()
        return jsonify(spotify_mod.search(q))
    except Exception as e:
        return jsonify(ok=False, error=str(e))

@app.post("/api/spotify/play")
def spotify_play():
    try:
        uri = str((request.json or {}).get("uri", "")).strip()
        return jsonify(spotify_mod.play_uri(uri))
    except Exception as e:
        return jsonify(ok=False, error=str(e))

# Tado
@app.get("/api/tado/status")
def tado_status():
    try:
        return jsonify(tado_mod.status())
    except Exception as e:
        return jsonify(ok=False, error=str(e))

@app.post("/api/tado/set_temp")
def tado_set_temp():
    try:
        p = request.json or {}
        zid = int(p.get("zone_id"))
        temp_c = float(p.get("temp_c"))
        return jsonify(tado_mod.set_temp(zid, temp_c))
    except Exception as e:
        return jsonify(ok=False, error=str(e))

# Hue
@app.get("/api/hue/lights")
def hue_lights():
    try:
        return jsonify(hue_mod.lights())
    except Exception as e:
        return jsonify(ok=False, error=str(e))

@app.post("/api/hue/toggle")
def hue_toggle():
    try:
        p = request.json or {}
        return jsonify(hue_mod.toggle(str(p.get("id")), bool(p.get("on"))))
    except Exception as e:
        return jsonify(ok=False, error=str(e))

@app.post("/api/hue/brightness")
def hue_brightness():
    try:
        p = request.json or {}
        return jsonify(hue_mod.brightness(str(p.get("id")), int(p.get("bri"))))
    except Exception as e:
        return jsonify(ok=False, error=str(e))

@app.post("/api/hue/all")
def hue_all():
    try:
        p = request.json or {}
        return jsonify(hue_mod.all_on(bool(p.get("on"))))
    except Exception as e:
        return jsonify(ok=False, error=str(e))

# System
@app.get("/api/system")
def system_info():
    try:
        return jsonify(system_get())
    except Exception as e:
        return jsonify(ok=False, error=str(e))

# Calendar
@app.get("/api/calendar")
def calendar_api():
    try:
        year = int(request.args.get("year"))
        month = int(request.args.get("month"))
        return jsonify(month_events(year, month))
    except Exception as e:
        return jsonify(ok=False, error=str(e))

def main():
    app.run(host=config.HOST, port=config.PORT)

if __name__ == "__main__":
    main()
