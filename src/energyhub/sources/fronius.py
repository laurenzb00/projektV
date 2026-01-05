from __future__ import annotations
import requests

def fetch_fronius(url: str, timeout: int = 8) -> dict:
    r = requests.get(url, timeout=timeout)
    r.raise_for_status()
    j = r.json()
    data = j.get("Body", {}).get("Data", {})
    site = data.get("Site", {})

    pv_w = float(site.get("P_PV") or 0.0)
    load_w = float(site.get("P_Load") or 0.0)
    grid_w = float(site.get("P_Grid") or 0.0)

    batt_w = 0.0
    for k in ("P_Akku", "P_Battery", "P_AkkuW"):
        if k in site and site.get(k) is not None:
            batt_w = float(site.get(k) or 0.0)
            break

    soc = None
    return {
        "pv_kw": pv_w / 1000.0,
        "load_kw": load_w / 1000.0,
        "grid_kw": grid_w / 1000.0,
        "battery_kw": batt_w / 1000.0,
        "soc": soc,
    }
