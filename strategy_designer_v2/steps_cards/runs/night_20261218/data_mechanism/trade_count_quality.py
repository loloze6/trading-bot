"""Stage (d), the trade count's quality (record: runs/NIGHT_20261218_DATA_MECHANISM_RUN.md).

The check, fixed before reading: the backtest's count (`number_of_trades` of local_data/kraken_<COIN>_1d.csv, written
from Kraken's OHLCVT archive to 2025-12-31) against the count the live bot would read (Kraken spot's public OHLC API,
daily, the last 720 days), on the days both hold before 2026-01-01 (the archive's part; after it the file was written
from the same API, equal by construction). Same exchange, same pair, same day: the counts should be equal. Reported
per coin: days compared, days equal, days within 1 %, the median and largest relative difference. The 19 portfolio
coins of the live list (the five final coins are not read).

  python3 -I .../trade_count_quality.py      -> trade_count_quality.json   (public endpoint, no key)
Why this cannot leak: it compares two records of past days; no decision reads it.
"""
import json
import time
import urllib.request
from pathlib import Path

import csv

HERE = Path(__file__).resolve().parent
BOT = HERE.parents[4] / "trading-bot"
LOCAL = BOT / "local_data"
FINAL = {"XLMUSD", "SOLUSD", "UNIUSD", "LINKUSD", "SHIBUSD"}
COINS = [c for c in json.loads((BOT / "portfolios/v8_24coins/portfolio.json").read_text())["coins"] if c not in FINAL]
PAIR = {"BTC": "XBT", "DOGE": "XDG"}


def api_counts(coin):
    base = coin[:-3]
    url = f"https://api.kraken.com/0/public/OHLC?pair={PAIR.get(base, base)}USD&interval=1440"
    with urllib.request.urlopen(url, timeout=30) as r:
        ans = json.load(r)
    if ans["error"]:
        raise RuntimeError(ans["error"])
    rows = next(v for k, v in ans["result"].items() if k != "last")
    return {time.strftime("%Y-%m-%d", time.gmtime(r[0])): int(r[7]) for r in rows}


def file_counts(coin):
    out = {}
    with open(LOCAL / f"kraken_{coin}_1d.csv") as f:
        for row in csv.DictReader(f):
            if row["number_of_trades"] not in ("", None):
                out[row["timestamp"][:10]] = int(float(row["number_of_trades"]))
    return out


def main():
    res = {}
    for coin in COINS:
        a, b = api_counts(coin), file_counts(coin)
        days = sorted(d for d in a if d in b and d < "2026-01-01")
        rel = sorted(abs(a[d] - b[d]) / max(b[d], 1) for d in days)
        res[coin] = {"days": len(days), "first": days[0] if days else None, "last": days[-1] if days else None,
                     "equal": sum(a[d] == b[d] for d in days), "within_1pct": sum(r <= 0.01 for r in rel),
                     "median_rel_diff": rel[len(rel) // 2] if rel else None, "max_rel_diff": rel[-1] if rel else None,
                     "api_minus_file_total": sum(a[d] - b[d] for d in days)}
        time.sleep(1.1)
        print(coin, res[coin], flush=True)
    (HERE / "trade_count_quality.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
