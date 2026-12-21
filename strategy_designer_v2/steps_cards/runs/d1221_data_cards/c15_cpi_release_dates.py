"""Cards #15 and #16: when is each month's US consumer price index published, and is it revised afterwards?
(session D, 2026-12-21; record: runs/D1221_DATA_CARDS_RUN.md.) BLS's release calendar refuses this host (403); ALFRED
(the St. Louis Fed's archive of each series as published on each date, free) serves the release dates of the CPI
release (`alfred.stlouisfed.org/release/downloaddates?rid=10&ff=txt`) and each date's vintage of the series
(`alfredgraph.csv?id=CPIAUCSL&vintage_date=D`). curl is used (ALFRED refuses Python's default client); calls spaced.
THE RULES (fixed before measuring):
  R1 the release dates 2016 to 2026: count per year, the days of the month they fall on, the weekdays.
  R2 the list checked against the vintages: for each vintage date D already fetched (CACHE_DIR, cpi_D.csv), the newest
     month it holds must be the month published on the last release date on or before D; a mismatch is listed.
  R3 (#16) revisions: for each January and July of 2016 to 2026, the month's value in the vintage of its release date
     (the first published value) against today's value (vintage 2026-12-20): revised when they differ by more than
     1e-9; the largest change in percent.
Why this cannot leak: it reads past publications after the fact; no decision reads it. Writes c15_cpi_release_dates.json.
  python3 -I .../c15_cpi_release_dates.py CACHE_DIR"""
import csv, json, re, subprocess, sys, time, datetime as dt
from pathlib import Path
HERE = Path(__file__).resolve().parent


def curl(url, f):
    if not f.exists():
        for attempt in range(6):
            r = subprocess.run(["curl", "-sS", "-m", "60", "-o", str(f), "-w", "%{http_code}", url], capture_output=True, text=True)
            time.sleep(4)
            if r.stdout == "200":
                return f
            f.unlink(missing_ok=True)
            time.sleep(30)
        raise RuntimeError(url)
    return f


def vintage(day, cache):
    f = curl(f"https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=CPIAUCSL&vintage_date={day}", cache / f"cpi_{day}.csv")
    return {r[0][:7]: float(r[1]) for r in csv.reader(open(f)) if r and r[0][:2] in ("19", "20") and r[1] not in (".", "")}


def main(cache):
    cache.mkdir(parents=True, exist_ok=True)
    txt = curl("https://alfred.stlouisfed.org/release/downloaddates?rid=10&ff=txt", cache / "release_dates_10.txt").read_text()
    dates = sorted(set(re.findall(r"^(\d{4}-\d{2}-\d{2})\s*$", txt, re.M)))
    rel = [d for d in dates if "2016" <= d[:4] <= "2026"]
    per_year = {}
    for d in rel:
        per_year[d[:4]] = per_year.get(d[:4], 0) + 1
    days_of_month = sorted({int(d[8:]) for d in rel})
    weekdays = sorted({dt.date.fromisoformat(d).strftime("%a") for d in rel})
    mism = []
    for f in sorted(cache.glob("cpi_*.csv")):
        day = f.stem[4:]
        v = vintage(day, cache)
        newest = max(v)
        last_rel = max(d for d in dates if d <= day)
        # the month published on last_rel: the newest month of the vintage of that date
        if newest != max(vintage(last_rel, cache)):
            mism.append((day, newest, last_rel))
    today = vintage("2026-12-20", cache)
    rev = {}
    for y in range(2016, 2027):
        for m in (1, 7):
            key = f"{y}-{m:02d}"
            later = [d for d in rel if d > f"{key}-31" and (d[:7] > key)]
            first = next((d for d in later if key in vintage(d, cache)), None)
            if first is None or key not in today:
                continue
            v0 = vintage(first, cache)[key]
            rev[key] = {"released": first, "first_value": v0, "value_today": today[key],
                        "changed": abs(today[key] - v0) > 1e-9, "change_pct": round(100 * (today[key] / v0 - 1), 4)}
    out = {"release_dates_2016_2026": rel, "per_year": per_year, "days_of_month": days_of_month, "weekdays": weekdays,
           "vintages_checked": len(list(cache.glob("cpi_*.csv"))), "mismatches": mism,
           "revision_sample": rev, "revised": sum(1 for v in rev.values() if v["changed"]), "sampled": len(rev),
           "largest_change_pct": max((abs(v["change_pct"]) for v in rev.values()), default=0)}
    (HERE / "c15_cpi_release_dates.json").write_text(json.dumps(out, indent=1))
    print(json.dumps({k: v for k, v in out.items() if k not in ("release_dates_2016_2026", "revision_sample")}, indent=1))
    for k, v in rev.items():
        print(k, v)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
