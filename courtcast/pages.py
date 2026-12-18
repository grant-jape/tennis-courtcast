"""Write the readable pages: areas, guides, their index pages, sitemap.xml and robots.txt.

    python -m courtcast.pages            # after courtcast.build: the next-hours table needs site/data/forecast.json

Runs on every deploy, so the "next hours" table on each area page is as fresh as the map. The pages are
plain HTML that reads the same without JavaScript, for people and search engines alike. Without a
forecast file the pages are still written, just without that table.
"""

import argparse
import json
import re
from datetime import datetime
from html import escape
from pathlib import Path

from .areas import AREAS, courts_in
from .build import ROOT, load_courts
from .guides import GUIDES

SITE = "https://tenniscourtcast.com/"
SEASONS = [("summer", "Summer (Jun–Aug)"), ("fall", "Fall (Sep–Nov)"), ("winter", "Winter (Dec–Feb)"),
           ("spring", "Spring (Mar–May)")]
HOURS = (8, 10, 12, 14, 16, 18)
MONTHS = "January February March April May June July August September October November December".split()
BY_SLUG = {a["slug"]: a for a in AREAS}
STATIC = ["", "about.html", "privacy.html", "terms.html"]   # hand-written pages, for the sitemap


def clock(h):
    return f"{h % 12 or 12} {'am' if h < 12 else 'pm'}"


def nice(day):
    d = datetime.fromisoformat(day)
    return f"{d:%B} {d.day}, {d.year}"


def table(head, rows, cls="tw"):
    def cells(tag, r):
        return "".join(f"<{tag}>{x}</{tag}>" for x in r)
    body = "\n".join(f"<tr>{cells('td', r)}</tr>" for r in rows)
    return f'<div class="{cls}"><table>\n<tr>{cells("th", head)}</tr>\n{body}\n</table></div>'


def page(path, title, desc, body, crumbs):
    """Wrap body in the shared page shell. The analytics and ad snippets come from about.html,
    so there's one copy to maintain."""
    about = (ROOT / "site" / "about.html").read_text(encoding="utf-8")
    snippets = re.search(r"  <!-- Google Analytics.*?(?=</head>)", about, re.S).group(0)
    trail = " › ".join(f'<a href="{h}">{escape(t)}</a>' for t, h in crumbs)
    url = SITE + path.removesuffix("index.html")
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)} · Tennis CourtCast</title>
  <meta name="description" content="{escape(desc)}">
  <link rel="canonical" href="{url}">
  <link rel="icon" href="../favicon.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Nunito:wght@500;700;800&amp;display=swap">
  <link rel="stylesheet" href="../pages.css">
{snippets}</head>
<body>
  <main>
    <nav class="crumbs" aria-label="Breadcrumb">{trail}</nav>
    <article class="card">
<h1>{escape(title)}</h1>
{body}
    </article>
    <footer class="muted"><a href="../">Live map</a> · <a href="../courts/index.html">Courts by area</a> · <a href="../guides/index.html">Guides</a> · <a href="../about.html">About</a> · <a href="../privacy.html">Privacy</a> · <a href="../terms.html">Terms</a></footer>
  </main>
</body>
</html>
"""


def share(season, hour):
    """How often an hour was playable, or "dark" when the sun is usually down."""
    h = season[str(hour)]
    return "dark" if h["light"] < 50 else f"{h['play']}%"


def calm_window(season, at_least=70):
    """Longest run of daylight start hours that were playable on `at_least` % of days: (first, last) or None."""
    best, run = [], []
    for h in range(7, 20):
        ok = season[str(h)]["light"] >= 80 and season[str(h)]["play"] >= at_least
        run = run + [h] if ok else []
        if len(run) > len(best):
            best = run
    return (best[0], best[-1]) if best else None


def window_text(season):
    w = calm_window(season)
    if w:
        return f"{clock(w[0])} to {clock(w[1])}" if w[1] > w[0] else f"around {clock(w[0])}"
    h = max((h for h in range(7, 20) if season[str(h)]["light"] >= 80), key=lambda h: season[str(h)]["play"])
    return f"none reached 7 in 10; the best was {clock(h)} ({season[str(h)]['play']}%)"


def next_hours(data, courts, count=10):
    """The coming daylight hours at the area's biggest site, from the live forecast."""
    by_id = {c["id"]: c for c in data["courts"]}
    here = [by_id[c["id"]] for c in courts if c["id"] in by_id]
    if not here:
        return ""
    big = max(here, key=lambda c: c["courts"] or 0)
    f = data["cells"][big["cell"]]
    rows = []
    for i, t in enumerate(data["times"]):
        if data["is_day"][i] and len(rows) < count:
            when = datetime.fromisoformat(t)
            rows.append((f"{when:%a} {clock(when.hour)}", f'<span class="band {f["b"][i]}">{f["s"][i]:.1f}</span>',
                         f"{f['g'][i]} mph", f"{f['t'][i]} °F", f"{f['p'][i]}%"))
    first = datetime.fromisoformat(data["times"][0])
    return (f"<h2>The next daylight hours</h2>\n<p>Forecast for {escape(big['name'])}, updated {first:%A, %B} {first.day} "
            f"around {clock(first.hour)}. For every court and the latest update, open the "
            f"<a href=\"../#court={big['id']}\">live map</a>.</p>\n"
            + table(("When", "Score", "Gusts", "Temp", "Rain"), rows, "tw hours"))


def area_page(a, courts, climate, data):
    c, here = climate["areas"][a["slug"]], courts_in(a, courts)
    city, total = escape(a["city"]), sum(int(x["courts"] or 1) for x in here)
    su = c["seasons"]["summer"]["16"]
    iffy = 100 - su["play"] - su["skip"]
    near = ", ".join(f'<a href="{n}.html">{escape(BY_SLUG[n]["city"])}</a>' for n in a["near"])
    body = [f'<p class="lead">{escape(a["intro"])}</p>']
    if data:
        body.append(next_hours(data, here))
    body += [
        f"<h2>When is it usually calm in {city}?</h2>",
        "<p>Start times that were playable (a score of 7 or more) on at least 7 days in 10 over the past year:</p>",
        "<ul>" + "".join(f"<li><strong>{n}:</strong> {window_text(c['seasons'][s])}</li>" for s, n in SEASONS) + "</ul>",
        "<p>And how often each hour was playable:</p>",
        table(["Season", *map(clock, HOURS)], [[n, *(share(c["seasons"][s], h) for h in HOURS)] for s, n in SEASONS]),
        f"<p>A low number usually means breezy, not impossible. At 4 pm in summer, {iffy}% of days rated Iffy and "
        f"{su['skip']}% rated Skip. The typical gust at that hour was {su['gust']} mph. Our "
        '<a href="../guides/playing-in-wind.html">wind guide</a> explains what that does to the ball.</p>',
        "<h2>Wind, heat and rain over the year</h2>",
        f"<ul><li><strong>Strong wind:</strong> {c['windy_days']} days with daytime gusts of 25 mph or more.</li>"
        f"<li><strong>Heat:</strong> {c['hot_days']} days that reached 95 °F.</li>"
        f"<li><strong>Rain:</strong> {c['wet_days']} days with a tenth of an inch or more.</li></ul>",
        f"<h2>Public courts in {city}</h2>",
        f"<p>Our map has {len(here)} park and college sites here, with about {total} courts. Tap a name to see its forecast. "
        "Rules, fees and reservations vary, and public access to college courts may be limited, so check before you go.</p>",
        table(("Where", "Type", "Courts"), [(f'<a href="../#court={x["id"]}">{escape(x["name"])}</a>',
                                             "College" if x["type"] == "college" else "Park", x["courts"] or "–") for x in here]),
        "<h2>Nearby areas</h2>",
        f"<p>Conditions can change a lot in a few miles: {near}.</p>",
        f'<p class="muted">About these numbers: they come from a year of archived hourly forecasts ({nice(climate["start"])} to '
        f'{nice(climate["end"])}) for one central point in {city}, scored with <a href="../about.html">the same rules as the map</a>, '
        'leaving out rain chance. They are model estimates, not measurements at the courts. Weather data by '
        '<a href="https://open-meteo.com/">Open-Meteo</a>; court locations and counts © '
        '<a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors.</p>',
    ]
    return page(f"courts/{a['slug']}.html", f"{a['city']} tennis courts: wind, weather and best times",
                f"When {a['city']}'s public tennis courts are calm, hour by hour and season by season, with the latest "
                f"forecast and {len(here)} places to play.",
                "\n".join(body), [("Map", "../"), ("Courts by area", "index.html")])


def area_link(a):
    return f'<a href="../courts/{a["slug"]}.html">{escape(a["city"])}</a>'


def fillers(climate):
    """The {{...}} tables and numbers used by the guides."""
    cl = climate["areas"]
    wet = [c["wet_days"] for c in cl.values()]

    def season_table(season):
        return table(["Area", *map(clock, HOURS)],
                     [[area_link(a), *(share(cl[a["slug"]]["seasons"][season], h) for h in HOURS)] for a in AREAS])

    rank = sorted(AREAS, key=lambda a: -cl[a["slug"]]["windy_days"])
    months = [(MONTHS[m - 1], f"{sum(c['windy_by_month'][str(m)] for c in cl.values()) / len(cl):.1f}",
               cl["fontana"]["windy_by_month"][str(m)]) for m in (9, 10, 11, 12, 1, 2, 3, 4, 5, 6, 7, 8)]
    return {"summer": season_table("summer"), "winter": season_table("winter"),
            "windy": table(("Area", "Days with gusts of 25+ mph"), [(area_link(a), cl[a["slug"]]["windy_days"]) for a in rank]),
            "months": table(("Month", f"Windy days, average of {len(cl)} areas", "Windy days, Fontana"), months),
            "wetmin": str(min(wet)), "wetmax": str(max(wet))}


def guide_page(g, climate):
    fill = fillers(climate)
    body = re.sub(r"\{\{(\w+)\}\}", lambda m: fill[m.group(1)], g["body"].strip())
    others = "".join(f'<li><a href="{o["slug"]}.html">{escape(o["title"])}</a></li>' for o in GUIDES if o is not g)
    body += f"\n<h2>More guides</h2>\n<ul>{others}</ul>"
    if "{{" in g["body"]:
        body += ('\n<p class="muted">Weather figures are model estimates from archived <a href="https://open-meteo.com/">Open-Meteo</a> '
                 f'forecasts, {nice(climate["start"])} to {nice(climate["end"])}, not measurements at the courts.</p>')
    return page(f"guides/{g['slug']}.html", g["title"], g["desc"], body, [("Map", "../"), ("Guides", "index.html")])


def areas_index(courts, climate):
    body = ['<p class="lead">Wind and weather can be completely different a few miles apart. Pick an area for its calmest '
            'hours, the latest forecast and a list of public courts.</p>']
    for part in dict.fromkeys(a["part"] for a in AREAS):
        rows = []
        for a in (x for x in AREAS if x["part"] == part):
            s = climate["areas"][a["slug"]]["seasons"]["summer"]
            rows.append((area_link(a), len(courts_in(a, courts)), share(s, 9), share(s, 16)))
        body += [f"<h2>{part}</h2>", table(("Area", "Places to play", "Playable at 9 am in summer", "At 4 pm"), rows)]
    body.append('<p>"Playable" means a score of 7 or more out of 10, counted over a year of hourly forecasts. '
                'Your city isn\'t here? All 850+ courts are on the <a href="../">live map</a>.</p>')
    return page("courts/index.html", "Tennis courts by area",
                f"Calmest hours, tennis weather and public courts for {len(AREAS)} areas of Los Angeles, Orange County and the Inland Empire.",
                "\n".join(body), [("Map", "../")])


def guides_index():
    items = "\n".join(f'<h2><a href="{g["slug"]}.html">{escape(g["title"])}</a></h2>\n<p>{escape(g["desc"])}</p>' for g in GUIDES)
    return page("guides/index.html", "Tennis weather guides",
                "Short, practical guides to wind, rain and timing for tennis players in Southern California.",
                '<p class="lead">Short guides to the weather that decides whether you play, based on the data behind the map.</p>\n'
                + items, [("Map", "../")])


def build(out, forecast=None):
    """Write everything under `out`. Returns the paths written."""
    courts = load_courts()
    climate = json.loads((ROOT / "data" / "climate.json").read_text(encoding="utf-8"))
    files = {"courts/index.html": areas_index(courts, climate), "guides/index.html": guides_index()}
    files |= {f"courts/{a['slug']}.html": area_page(a, courts, climate, forecast) for a in AREAS}
    files |= {f"guides/{g['slug']}.html": guide_page(g, climate) for g in GUIDES}
    urls = "".join(f"  <url><loc>{SITE}{p.removesuffix('index.html')}</loc></url>\n" for p in STATIC + list(files))
    files["sitemap.xml"] = ('<?xml version="1.0" encoding="UTF-8"?>\n'
                            f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    files["robots.txt"] = f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n"
    for p, text in files.items():
        (out / p).parent.mkdir(parents=True, exist_ok=True)
        (out / p).write_text(text, encoding="utf-8", newline="\n")
    return list(files)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "site"))
    ap.add_argument("--forecast", default=str(ROOT / "site" / "data" / "forecast.json"))
    args = ap.parse_args()
    f = Path(args.forecast)
    done = build(Path(args.out), json.loads(f.read_text(encoding="utf-8")) if f.exists() else None)
    print(f"wrote {len(done)} pages and files" + ("" if f.exists() else " (no forecast file: left out the next-hours tables)"))


if __name__ == "__main__":
    main()
