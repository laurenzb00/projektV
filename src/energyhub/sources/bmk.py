from __future__ import annotations
import requests
import re

def fetch_bmk(url: str, timeout: int = 8) -> dict:
    r = requests.get(url, timeout=timeout)
    r.raise_for_status()
    txt = r.text

    def find(key: str):
        m = re.search(rf"{re.escape(key)}\s*[:=]\s*([-\d\.]+)", txt, re.IGNORECASE)
        if m:
            try:
                return float(m.group(1))
            except Exception:
                return None
        return None

    return {
        "boiler_temp": find("boiler_temp"),
        "outside_temp": find("outside_temp"),
        "buffer_top": find("buffer_top"),
        "buffer_mid": find("buffer_mid"),
        "buffer_bottom": find("buffer_bottom"),
        "hot_water": find("hot_water"),
    }
