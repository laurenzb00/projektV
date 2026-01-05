from __future__ import annotations
import os
from typing import Any
from phue import Bridge

def _bridge() -> Bridge:
    ip = os.getenv("HUE_BRIDGE_IP", "")
    key = os.getenv("HUE_APP_KEY", "")
    if not ip or not key:
        raise RuntimeError("HUE_BRIDGE_IP / HUE_APP_KEY not set")
    b = Bridge(ip=ip)
    b.username = key
    return b

def lights() -> dict[str, Any]:
    b = _bridge()
    data = b.get_api().get("lights", {})
    out = []
    for lid, info in data.items():
        st = info.get("state", {})
        out.append({"id": lid, "name": info.get("name"), "on": bool(st.get("on")), "bri": st.get("bri")})
    return {"ok": True, "lights": out}

def toggle(light_id: str, on: bool) -> dict:
    b = _bridge()
    b.set_light(int(light_id), "on", bool(on))
    return {"ok": True}

def brightness(light_id: str, bri: int) -> dict:
    b = _bridge()
    bri = max(1, min(254, int(bri)))
    b.set_light(int(light_id), "bri", bri)
    return {"ok": True, "bri": bri}

def all_on(on: bool) -> dict:
    b = _bridge()
    for l in b.get_light_objects("id"):
        b.set_light(int(l), "on", bool(on))
    return {"ok": True}
