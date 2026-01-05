from __future__ import annotations
import os
from pathlib import Path
from typing import Any

import spotipy
from spotipy.oauth2 import SpotifyOAuth

def _client() -> spotipy.Spotify:
    cache_path = os.getenv("SPOTIFY_CACHE_PATH", str(Path.home() / ".cache-spotify"))
    scope = "user-read-currently-playing user-modify-playback-state user-read-playback-state"
    auth = SpotifyOAuth(scope=scope, cache_path=cache_path, open_browser=False)
    return spotipy.Spotify(auth_manager=auth)

def status() -> dict[str, Any]:
    sp = _client()
    pb = sp.current_playback()
    if not pb:
        return {"ok": True, "playing": False, "item": None}
    item = pb.get("item")
    imgs = (item or {}).get("album", {}).get("images", [])
    image = imgs[0]["url"] if imgs else None
    return {
        "ok": True,
        "playing": bool(pb.get("is_playing")),
        "progress_ms": pb.get("progress_ms"),
        "device": pb.get("device"),
        "volume_percent": (pb.get("device") or {}).get("volume_percent"),
        "item": {
            "name": item.get("name") if item else None,
            "artists": ", ".join([a.get("name","") for a in (item or {}).get("artists", [])]),
            "album": (item or {}).get("album", {}).get("name"),
            "image": image,
            "duration_ms": item.get("duration_ms") if item else None,
            "uri": item.get("uri") if item else None,
        } if item else None,
    }

def playpause() -> dict:
    sp = _client()
    pb = sp.current_playback()
    if pb and pb.get("is_playing"):
        sp.pause_playback()
        return {"ok": True, "action": "pause"}
    sp.start_playback()
    return {"ok": True, "action": "play"}

def next_track() -> dict:
    _client().next_track()
    return {"ok": True}

def prev_track() -> dict:
    _client().previous_track()
    return {"ok": True}

def set_volume(vol: int) -> dict:
    vol = max(0, min(100, int(vol)))
    _client().volume(vol)
    return {"ok": True, "volume": vol}

def search(q: str, limit: int = 10) -> dict:
    sp = _client()
    return {"ok": True, "results": sp.search(q=q, type="track", limit=limit)}

def play_uri(uri: str) -> dict:
    sp = _client()
    if uri.startswith("spotify:track:"):
        sp.start_playback(uris=[uri])
    else:
        sp.start_playback(context_uri=uri)
    return {"ok": True}
