from __future__ import annotations
import sqlite3
from pathlib import Path

SCHEMA = [
    "CREATE TABLE IF NOT EXISTS fronius(\n"
    "  ts TEXT PRIMARY KEY,\n"
    "  pv_kw REAL,\n"
    "  grid_kw REAL,\n"
    "  battery_kw REAL,\n"
    "  load_kw REAL,\n"
    "  soc REAL\n"
    ");",
    "CREATE TABLE IF NOT EXISTS bmk(\n"
    "  ts TEXT PRIMARY KEY,\n"
    "  boiler_temp REAL,\n"
    "  outside_temp REAL,\n"
    "  buffer_top REAL,\n"
    "  buffer_mid REAL,\n"
    "  buffer_bottom REAL,\n"
    "  hot_water REAL\n"
    ");",
]

def connect(db_path: Path) -> sqlite3.Connection:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(str(db_path), timeout=30, check_same_thread=False)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA journal_mode=WAL;")
    con.execute("PRAGMA synchronous=NORMAL;")
    con.execute("PRAGMA busy_timeout=30000;")
    for stmt in SCHEMA:
        con.execute(stmt)
    con.commit()
    return con
