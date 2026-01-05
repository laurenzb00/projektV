from __future__ import annotations
import os
from typing import Any
from PyTado import Tado

def _client() -> Tado:
    user = os.getenv("TADO_USER", "")
    pw = os.getenv("TADO_PASS", "")
    if not user or not pw:
        raise RuntimeError("TADO_USER / TADO_PASS not set")
    return Tado(user, pw)

def status() -> dict[str, Any]:
    t = _client()
    home_id = t.get_me()["homes"][0]["id"]
    zones = t.get_zones(home_id)
    out = []
    for z in zones:
        zid = z["id"]
        st = t.get_state(home_id, zid)
        out.append({
            "id": zid,
            "name": z.get("name"),
            "temperature": st.get("sensorDataPoints", {}).get("insideTemperature", {}).get("celsius"),
            "humidity": st.get("sensorDataPoints", {}).get("humidity", {}).get("percentage"),
            "setpoint": st.get("setting", {}).get("temperature", {}).get("celsius"),
            "power": st.get("activityDataPoints", {}).get("heatingPower", {}).get("percentage"),
        })
    return {"ok": True, "home_id": home_id, "zones": out}

def set_temp(zone_id: int, temp_c: float) -> dict:
    t = _client()
    home_id = t.get_me()["homes"][0]["id"]
    t.set_temperature(home_id, int(zone_id), float(temp_c))
    return {"ok": True}
