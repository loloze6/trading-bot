"""Card #24, the size of moves the options market expects (implied volatility) (session D, 2026-12-21; record:
runs/D1221_DATA_CARDS_RUN.md).
THE RULES (fixed before measuring):
  V1 coverage of Deribit's volatility index (DVOL), daily, for BTC (stored: trading-bot/local_data/
     deribit_DVOL_BTC_1d.csv), ETH and SOL (new calls): first and last day, days missing.
  V2 revisions: the stored BTC values against a new call (the daily candle's close): revised when they differ by more
     than 1e-9.
Why this cannot leak: it compares histories after the fact; no decision reads it. Writes c24_implied_vol.json.
  python3 -I .../c24_implied_vol.py"""
import csv, json, time, urllib.request, datetime as dt
from pathlib import Path
HERE = Path(__file__).resolve().parent
LOCAL = HERE.parents[3] / "trading-bot/local_data"


def series(cur):
    out, end = {}, int(time.time() * 1000)
    for i in range(10):
        u = f"https://www.deribit.com/api/v2/public/get_volatility_index_data?currency={cur}&start_timestamp=1577836800000&end_timestamp={end}&resolution=86400"
        r = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read())["result"]
        for t, o, h, l, c in r["data"]:
            out[dt.datetime.utcfromtimestamp(t / 1000).date().isoformat()] = c
        if not r.get("continuation"):
            break
        end = r["continuation"]
        time.sleep(0.5)
    return out


res = {}
stored = {r["date"]: float(r["dvol"]) for r in csv.DictReader(open(LOCAL / "deribit_DVOL_BTC_1d.csv"))}
for cur in ("BTC", "ETH", "SOL"):
    s = series(cur)
    d = sorted(s)
    if not d:
        res[cur] = {"days": 0}
        continue
    full = (dt.date.fromisoformat(d[-1]) - dt.date.fromisoformat(d[0])).days + 1
    res[cur] = {"first": d[0], "last": d[-1], "days": len(d), "missing": full - len(d)}
    if cur == "BTC":
        common = sorted(set(stored) & set(s))
        res[cur].update({"rev_compared": len(common), "rev_changed": sum(1 for x in common if abs(stored[x] - s[x]) > 1e-9),
                         "rev_examples": [(x, stored[x], s[x]) for x in common if abs(stored[x] - s[x]) > 1e-9][:5]})
(HERE / "c24_implied_vol.json").write_text(json.dumps(res, indent=1))
print(json.dumps(res, indent=1))
