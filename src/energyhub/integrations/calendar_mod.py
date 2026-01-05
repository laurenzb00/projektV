from __future__ import annotations
import datetime as dt
from typing import Any
import requests
import icalendar
import recurring_ical_events
import pytz
from .. import config

_CACHE: dict[str, Any] = {"key": None, "ts": None, "events": []}
_CACHE_TTL_S = 60

def _now() -> dt.datetime:
    return dt.datetime.now(pytz.timezone(config.CALENDAR_TZ))

def _fetch_ics(url: str) -> bytes:
    r = requests.get(url, timeout=12)
    r.raise_for_status()
    return r.content

def _norm(x):
    tz = pytz.timezone(config.CALENDAR_TZ)
    if isinstance(x, dt.date) and not isinstance(x, dt.datetime):
        return tz.localize(dt.datetime.combine(x, dt.time.min))
    if isinstance(x, dt.datetime) and x.tzinfo is None:
        return tz.localize(x)
    return x

def month_events(year: int, month: int) -> dict[str, Any]:
    tz = pytz.timezone(config.CALENDAR_TZ)
    start = tz.localize(dt.datetime(year, month, 1, 0, 0, 0))
    end = tz.localize(dt.datetime(year + (1 if month==12 else 0), 1 if month==12 else month+1, 1, 0, 0, 0))
    key = f"{year:04d}-{month:02d}"
    now = _now()
    if _CACHE["key"] == key and _CACHE["ts"] and (now - _CACHE["ts"]).total_seconds() < _CACHE_TTL_S:
        return {"ok": True, "year": year, "month": month, "events": _CACHE["events"]}

    evs = []
    for url in config.CALENDAR_URLS:
        try:
            cal = icalendar.Calendar.from_ical(_fetch_ics(url))
            events = recurring_ical_events.of(cal).between(start, end)
            for e in events:
                summary = str(e.get("SUMMARY", "")).strip()
                s = _norm(e.get("DTSTART").dt)
                en = _norm(e.get("DTEND").dt) if e.get("DTEND") else None
                evs.append({
                    "summary": summary,
                    "start": s.isoformat(),
                    "end": en.isoformat() if en else None,
                    "all_day": isinstance(e.get("DTSTART").dt, dt.date) and not isinstance(e.get("DTSTART").dt, dt.datetime),
                })
        except Exception:
            continue

    _CACHE.update({"key": key, "ts": now, "events": evs})
    return {"ok": True, "year": year, "month": month, "events": evs}
