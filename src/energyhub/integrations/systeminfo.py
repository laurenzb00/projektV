from __future__ import annotations
import psutil, time
from typing import Any

def get() -> dict[str, Any]:
    vm = psutil.virtual_memory()
    du = psutil.disk_usage("/")
    cpu = psutil.cpu_percent(interval=0.2)
    boot = psutil.boot_time()
    uptime_s = int(time.time() - boot)
    temp = None
    try:
        temps = psutil.sensors_temperatures()
        for k in ("cpu_thermal", "coretemp"):
            if k in temps and temps[k]:
                temp = temps[k][0].current
                break
    except Exception:
        temp = None
    return {
        "ok": True,
        "cpu_percent": cpu,
        "ram_percent": vm.percent,
        "disk_percent": du.percent,
        "cpu_temp_c": temp,
        "uptime_s": uptime_s,
    }
