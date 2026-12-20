"""Stage (d), funding's quality (record: runs/NIGHT_20261218_DATA_MECHANISM_RUN.md). Two checks, fixed before reading:

1. **Not revised:** the file's Kraken rows (local_data/krakenfutures_<COIN>_funding_1h.csv, fetched 2026-12-17) against
   a new call of the same public history now (`historicalfundingrates`, `relativeFundingRate`), on every hour both
   hold. Pass: equal to 1e-15 on every hour (the series is a settled rate, never rewritten).
2. **What the operator's bulk Kraken export would replace:** per coin, the hours of the file that are Binance's
   stand-in from the export's first day (2022-03-22) or the coin's Kraken perpetual's first day (the first row of its
   analytics file), whichever is later, to the start of Kraken's own rows (2025-12-10); and the stand-in hours before
   that, which the export cannot replace.
The 19 portfolio coins of the live list (the five final coins are not read).

  python3 -I .../funding_quality.py      -> funding_quality.json   (public endpoint, no key)
Why this cannot leak: it compares two records of past hours; no decision reads it.
"""
import csv
import json
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOT = HERE.parents[4] / "trading-bot"
LOCAL = BOT / "local_data"
FINAL = {"XLMUSD", "SOLUSD", "UNIUSD", "LINKUSD", "SHIBUSD"}
COINS = [c for c in json.loads((BOT / "portfolios/v8_24coins/portfolio.json").read_text())["coins"] if c not in FINAL]
PF = {"BTC": "XBT"}
EXPORT_FROM, OWN_FROM = "2022-03-22", "2025-12-10"


def api(coin):
    base = coin[:-3]
    url = f"https://futures.kraken.com/derivatives/api/v4/historicalfundingrates?symbol=PF_{PF.get(base, base)}USD"
    with urllib.request.urlopen(url, timeout=30) as r:
        rates = json.load(r)["rates"]
    return {r["timestamp"][:13].replace("T", " "): float(r["relativeFundingRate"]) for r in rates}


def file_rows(coin):
    out = {}
    with open(LOCAL / f"krakenfutures_{coin}_funding_1h.csv") as f:
        for row in csv.DictReader(f):
            if row["funding_rate"]:
                out[row["timestamp"][:13]] = float(row["funding_rate"])
    return out


def perp_first_day(coin):
    with open(LOCAL / f"krakenfutures_{coin}_analytics_1d.csv") as f:
        return next(csv.DictReader(f))["timestamp"][:10]


def main():
    res = {}
    for coin in COINS:
        a, b = api(coin), file_rows(coin)
        both = sorted(h for h in a if h in b)
        diff = [h for h in both if abs(a[h] - b[h]) > 1e-15]
        stand = sorted(h for h in b if h < OWN_FROM)
        start = max(EXPORT_FROM, perp_first_day(coin))
        replace = [h for h in stand if h >= start]
        res[coin] = {"hours_both": len(both), "first_both": both[0] if both else None, "last_both": both[-1] if both else None,
                     "hours_changed": len(diff), "changed_sample": [(h, b[h], a[h]) for h in diff[:3]],
                     "api_first": min(a), "file_first": min(b),
                     "perp_first_day": perp_first_day(coin),
                     "stand_in_rows": len(stand), "stand_in_rows_export_would_replace": len(replace),
                     "export_would_cover_from": start}
        print(coin, {k: v for k, v in res[coin].items() if k != "changed_sample"}, flush=True)
        time.sleep(0.5)
    res["_checked_utc"] = datetime.now(timezone.utc).isoformat()
    (HERE / "funding_quality.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
