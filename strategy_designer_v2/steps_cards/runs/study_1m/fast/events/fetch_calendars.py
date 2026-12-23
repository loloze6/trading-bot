"""Dates of scheduled announcements and of expiries, in UTC seconds. No price is read.
  /root/venv/bin/python events/fetch_calendars.py   -> events/share/calendar.csv (kind, utc, known_ahead)
- fomc: the Federal Reserve's own pages; the hour is read on each statement ("For release at ..."). A meeting counts as scheduled (known_ahead 1) only if the page does not
  call it unscheduled / a conference call / a notation vote; the others have known_ahead 0 and are used only from their release on.
- cpi, jobs: ALFRED's release dates (releases 10 and 50), 08:30 New York (the publisher's usual hour, not checked release by release). Two dates in a month: the later one is kept
  (the first is the yearly revision of the seasonal factors). In late 2025 a government shutdown moved them.
- expiry: Deribit's rule, 08:00 UTC: every Friday (expiry_week), the month's last Friday (expiry_month), the last of March, June, September, December (expiry_quarter).
Why this can't leak: the dates are published a year ahead, the expiries follow a rule; no result of an announcement is in the file."""
import csv, re, subprocess, time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo
NY = ZoneInfo("America/New_York"); HERE = Path(__file__).resolve().parent; OUT = HERE / "share"; OUT.mkdir(exist_ok=True)
def curl(u):
    for k in range(5):
        r = subprocess.run(["curl", "-sS", "-m", "60", u], capture_output=True, text=True).stdout
        if len(r) > 300: return r
        time.sleep(5 * (k + 1))
    raise RuntimeError(u)
ny = lambda d, h, m: datetime(d.year, d.month, d.day, h, m, tzinfo=NY).astimezone(timezone.utc)
rows = []
F = "https://www.federalreserve.gov/monetarypolicy/"
hist = {y: curl(f"{F}fomchistorical{y}.htm") for y in range(2016, 2021)}; cal = curl(F + "fomccalendars.htm")
days = sorted({d for t in [*hist.values(), cal] for d in re.findall(r"monetary(20\d{6})a\.htm", t)})
sched = set()
for y, t in hist.items():     # headings such as "January 28-29 Meeting - 2020", "March 15 (unscheduled)", "March 3 Conference Call"
    for h in re.findall(r"<h5[^>]*>(.*?)</h5>", t, re.S):
        h = re.sub(r"<[^>]+>|\s+", " ", h).strip(); m = re.match(r"([A-Z][a-z]+)(?:/([A-Z][a-z]+))? ?(\d+)(?:-(\d+))?(.*)", h)
        if m and "Meeting" in h and not re.search("unscheduled|cancel|conference|notation", h, re.I):
            mo = m[2] or m[1]; sched.add(datetime.strptime(f"{mo[:3]} {m[4] or m[3]} {y}", "%b %d %Y").strftime("%Y%m%d"))
for d in days:
    p = curl(f"https://www.federalreserve.gov/newsevents/pressreleases/monetary{d}a.htm"); m = re.search(r"For (?:immediate )?release at (\d+):(\d+) ([ap])\.m\.", p); D = datetime.strptime(d, "%Y%m%d")
    title = re.sub(r"\s+", " ", (re.search(r'<h3 class="title">(.*?)</h3>', p, re.S) or ["", "?"])[1])
    if not re.search("FOMC statement|issues .*statement", title): print("not a statement:", d, title); continue
    if not m: print("no hour:", d, title); continue
    a = d in sched if D.year <= 2020 else True   # from 2021 every statement was that of a scheduled meeting (8 a year)
    rows.append(("fomc", ny(D, int(m[1]) % 12 + 12 * (m[3] == "p"), int(m[2])), int(a)))
for k, rid in (("cpi", 10), ("jobs", 50)):
    L = sorted(set(re.findall(r"^(20[12]\d-\d\d-\d\d)\s*$", curl(f"https://alfred.stlouisfed.org/release/downloaddates?rid={rid}&ff=txt"), re.M))); last = {}
    for d in L: last[d[:7]] = d
    rows += [(k, ny(datetime.fromisoformat(d), 8, 30), 1) for d in last.values() if "2016" <= d[:4] <= "2026"]
d = datetime(2016, 1, 1, 8, tzinfo=timezone.utc)      # a Friday
while d.year < 2027:
    rows.append(("expiry_week", d, 1))
    if (d + timedelta(7)).month != d.month: rows.append(("expiry_month", d, 1)); rows += [("expiry_quarter", d, 1)] * (d.month % 3 == 0)
    d += timedelta(7)
rows.sort(key=lambda r: (r[0], r[1]))
with open(OUT / "calendar.csv", "w", newline="") as f: w = csv.writer(f); w.writerow(["kind", "utc", "known_ahead"]); [w.writerow([k, t.strftime("%Y-%m-%d %H:%M"), a]) for k, t, a in rows]
import collections; print(collections.Counter((k, t.year) for k, t, a in rows if k in ("fomc", "cpi", "jobs"))); print([(t, a) for k, t, a in rows if k == "fomc" and not a])
