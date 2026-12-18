"""Summarise a year of hourly weather for each area page: data/climate.json.

    python scripts/build_climate.py            # fetch, summarise, write
    python scripts/build_climate.py --cache D  # keep the raw downloads in D and reuse them

Run by hand about once a year, not on every deploy. It asks Open-Meteo's Historical Forecast API
for the same model the live map uses (config.MODEL) and scores every hour with courtcast/score.py,
so "usually playable" on an area page means the same as green on the map.

These are archived FORECASTS for one point per area, not measurements at the courts. Rain chance is
left out, so hours are scored on modelled rain, wind and temperature only.
"""

import argparse
import json
import statistics as st
import sys
import time
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from courtcast import config as C  # noqa: E402
from courtcast.areas import AREAS, courts_in  # noqa: E402
from courtcast.build import load_courts  # noqa: E402
from courtcast.score import Hour, score_hour  # noqa: E402

API = "https://historical-forecast-api.open-meteo.com/v1/forecast"
START, END = "2025-12-01", "2026-11-30"   # twelve whole months
VARS = ["temperature_2m", "precipitation", "wind_speed_10m", "wind_gusts_10m", "is_day"]
PLAY_HOURS = range(7, 21)                 # starts from 7 am to 8 pm
SEASONS = {"winter": (12, 1, 2), "spring": (3, 4, 5), "summer": (6, 7, 8), "fall": (9, 10, 11)}


def centre(courts):
    return round(st.mean(c["lat"] for c in courts), 4), round(st.mean(c["lon"] for c in courts), 4)


def fetch(lat, lon):
    q = urllib.parse.urlencode({
        "latitude": lat, "longitude": lon, "start_date": START, "end_date": END, "hourly": ",".join(VARS),
        "models": C.MODEL, "timezone": C.TIMEZONE, "temperature_unit": "fahrenheit",
        "wind_speed_unit": "mph", "precipitation_unit": "inch"})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(f"{API}?{q}", timeout=90) as r:
                return json.load(r)["hourly"]
        except OSError:
            if attempt == 3:
                raise
            time.sleep(10 * 2 ** attempt)


def scored_hours(h):
    """One dict per hour that has data, scored by the live rules (without a rain chance)."""
    rain = [x or 0.0 for x in h["precipitation"]]
    for i in range(3, len(h["time"])):
        t, w, g = h["temperature_2m"][i], h["wind_speed_10m"][i], h["wind_gusts_10m"][i]
        if None in (t, w, g):
            continue
        _, band, _ = score_hour(Hour(t, 0, rain[i], rain[i - 1], rain[i - 2] + rain[i - 3], w, g))
        day, hour = h["time"][i].split("T")
        yield {"day": day, "month": int(day[5:7]), "hour": int(hour[:2]), "t": t, "g": g, "r": rain[i],
               "band": band, "light": bool(h["is_day"][i])}


def summarise(h):
    rows = list(scored_hours(h))
    out = {"hours": len(rows), "seasons": {}}
    for name, months in SEASONS.items():
        by = {}
        for hr in PLAY_HOURS:
            x = [r for r in rows if r["month"] in months and r["hour"] == hr]
            share = lambda test: round(100 * sum(map(test, x)) / len(x))  # noqa: E731, B023
            by[hr] = {"gust": round(st.median(r["g"] for r in x)), "temp": round(st.median(r["t"] for r in x)),
                      "play": share(lambda r: r["band"] == "play"), "skip": share(lambda r: r["band"] == "skip"),
                      "light": share(lambda r: r["light"])}
        out["seasons"][name] = by
    days = {}
    for r in rows:
        d = days.setdefault(r["day"], {"rain": 0.0, "gust": 0.0, "hi": -99.0, "month": r["month"]})
        d["rain"] += r["r"]
        d["hi"] = max(d["hi"], r["t"])
        if r["light"]:
            d["gust"] = max(d["gust"], r["g"])
    out["days"] = len(days)
    out["wet_days"] = sum(d["rain"] >= 0.1 for d in days.values())
    out["windy_days"] = sum(d["gust"] >= C.WIND_SKIP_GUST for d in days.values())
    out["hot_days"] = sum(d["hi"] >= 95 for d in days.values())
    out["windy_by_month"] = {m: sum(d["month"] == m and d["gust"] >= C.WIND_SKIP_GUST for d in days.values())
                             for m in range(1, 13)}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache")
    cache = ap.parse_args().cache
    courts = load_courts()

    def one(a):
        lat, lon = centre(courts_in(a, courts))
        f = Path(cache) / f"{a['slug']}.json" if cache else None
        if f and f.exists():
            return lat, lon, json.loads(f.read_text())
        h = fetch(lat, lon)
        if f:
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(json.dumps(h))
        return lat, lon, h

    # A year counts as ~26 calls, so all areas together (~470) fit under Open-Meteo's 600 a minute.
    with ThreadPoolExecutor(3) as pool:
        got = list(pool.map(one, AREAS))
    areas = {a["slug"]: {"lat": la, "lon": lo, **summarise(h)} for a, (la, lo, h) in zip(AREAS, got)}
    out = ROOT / "data" / "climate.json"
    out.write_text(json.dumps({"start": START, "end": END, "model": C.MODEL, "areas": areas}, separators=(",", ":")),
                   encoding="utf-8")
    print(f"wrote {out}: {len(areas)} areas")


if __name__ == "__main__":
    main()
