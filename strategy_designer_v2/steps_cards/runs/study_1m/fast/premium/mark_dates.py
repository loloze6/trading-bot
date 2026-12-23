"""Does final_us.py's fetch of the mark price work? Counts and dates ONLY (allowed by the study session, 2026-12-24): the price is thrown away as each page arrives.  VENV_PYTHON mark_dates.py"""
import json, pandas as pd, fetch as f
T, a, z = f.T, "2022-03-22", "2026-09-01"
def one(j): c, t = j; y = json.loads(f.get(f"https://futures.kraken.com/api/charts/v1/mark/PF_{'XBT' if c == 'BTC' else c}USD/1h?from={t}&to={min(t + 1000 * 3600, T(z)) - 3600}", b'{"candles": []}')); return c, [q["time"] for q in y["candles"]]
r = {}
for c, x in f.many(one, [(c, t) for c in f.COINS for t in range(T(a), T(z), 1000 * 3600)], 6): r.setdefault(c, set()).update(x)
for c, x in r.items():
    x = sorted(x)
    if not x: print(c, "NONE"); continue
    s = pd.to_datetime(x, unit="ms"); print(c, len(s), s[0], s[-1], "holes", int((s[-1] - s[0]) / pd.Timedelta("1h")) + 1 - len(s), "off the hour", int((s != s.floor("h")).sum()))
