from __future__ import annotations
import time
import logging
from datetime import datetime

from . import config
from .db import connect
from .sources.fronius import fetch_fronius
from .sources.bmk import fetch_bmk

LOG = logging.getLogger("energyhub.collector")

def _ts() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
    config.DATA_DIR.mkdir(parents=True, exist_ok=True)
    con = connect(config.DB_PATH)
    LOG.info("Collector started. DB=%s", config.DB_PATH)

    while True:
        ts = _ts()

        try:
            f = fetch_fronius(config.FRONIUS_URL)
            con.execute(
                "INSERT OR REPLACE INTO fronius(ts,pv_kw,grid_kw,battery_kw,load_kw,soc) VALUES (?,?,?,?,?,?)",
                (ts, f["pv_kw"], f["grid_kw"], f["battery_kw"], f["load_kw"], f.get("soc")),
            )
        except Exception as e:
            LOG.warning("Fronius fetch failed: %s", e)

        try:
            b = fetch_bmk(config.BMK_URL)
            con.execute(
                "INSERT OR REPLACE INTO bmk(ts,boiler_temp,outside_temp,buffer_top,buffer_mid,buffer_bottom,hot_water) VALUES (?,?,?,?,?,?,?)",
                (ts, b.get("boiler_temp"), b.get("outside_temp"), b.get("buffer_top"), b.get("buffer_mid"), b.get("buffer_bottom"), b.get("hot_water")),
            )
        except Exception as e:
            LOG.warning("BMK fetch failed: %s", e)

        con.commit()
        time.sleep(5)

if __name__ == "__main__":
    main()
