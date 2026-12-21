"""Card #10, liquidity near the price, on our venue (session D, 2026-12-21; record: runs/D1221_DATA_CARDS_RUN.md).
THE RULES (fixed before measuring): Kraken Futures analytics `orderbook` (daily: best bid and ask, the depth within
0.05 % to 10 % of the best price, each side), 24 coins (dates and counts only for the final five):
  L1 coverage: first and last day, days missing between them.
  L2 (19 non-final coins): the median spread (best ask over best bid - 1) and the median depth within 0.1 % on the bid
     side, in coins and in dollars (depth x best bid), so the cards say how deep each coin's book is.
Why this cannot leak: it reads histories after the fact; no decision reads it. Writes c10_liquidity.json.
  VENV_PYTHON -I .../c10_liquidity.py CACHE_DIR"""
import json, sys, time, urllib.request
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent
COINS = ["AAVE", "ADA", "ALGO", "ATOM", "AVAX", "BCH", "BTC", "CRV", "DOGE", "DOT", "ETH", "FIL", "GRT", "INJ", "LDO",
         "LTC", "NEAR", "TRX", "XRP", "XLM", "SOL", "UNI", "LINK", "SHIB"]
FINAL = {"XLM", "SOL", "UNI", "LINK", "SHIB"}


def main(cache):
    cache.mkdir(parents=True, exist_ok=True)
    out = {}
    for c in COINS:
        f = cache / f"ob_{c}.json"
        if not f.exists():
            s = f"PF_{'XBT' if c == 'BTC' else c}USD"
            f.write_bytes(urllib.request.urlopen(urllib.request.Request(
                f"https://futures.kraken.com/api/charts/v1/analytics/{s}/orderbook?interval=86400&since=1672531200",
                headers={"User-Agent": "Mozilla/5.0"}), timeout=90).read())
            time.sleep(0.4)
        res = json.loads(f.read_text())["result"]
        days = pd.to_datetime(res["timestamp"], unit="s")
        full = pd.date_range(days.min(), days.max(), freq="D")
        r = {"first": str(days.min().date()), "last": str(days.max().date()), "days": len(days), "missing": len(full.difference(days))}
        if c not in FINAL:
            bid = np.array(res["data"]["bid"]["bestPrice"], dtype=float)
            ask = np.array(res["data"]["ask"]["bestPrice"], dtype=float)
            dep = np.array(res["data"]["bid"]["liquidity01"], dtype=float)
            r.update({"median_spread_pct": round(100 * float(np.median(ask / bid - 1)), 4),
                      "median_depth01_coins": float(np.median(dep)), "median_depth01_usd": round(float(np.median(dep * bid)))})
        out[c] = r
    (HERE / "c10_liquidity.json").write_text(json.dumps(out, indent=1))
    for c, r in out.items():
        print(c, r)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
