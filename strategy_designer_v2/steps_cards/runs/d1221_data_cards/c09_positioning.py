"""Card #9, which side traders hold, on our venue (session D, 2026-12-21; record: runs/D1221_DATA_CARDS_RUN.md).
THE RULES (fixed before measuring), Kraken Futures analytics `long-short-info` and `top-traders`, daily, 24 coins
(dates and counts only for the final five):
  S1 coverage: first and last day, days missing between them.
  S2 how many accounts stand behind the share (19 non-final coins): the median daily count of accounts (long + short),
     all accounts and the top 20 %; a share made of fewer than 100 accounts on a day is noted as thin.
Why this cannot leak: it reads histories after the fact; no decision reads it. Writes c09_positioning.json.
  VENV_PYTHON -I .../c09_positioning.py CACHE_DIR"""
import json, sys, time, urllib.request
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent
COINS = ["AAVE", "ADA", "ALGO", "ATOM", "AVAX", "BCH", "BTC", "CRV", "DOGE", "DOT", "ETH", "FIL", "GRT", "INJ", "LDO",
         "LTC", "NEAR", "TRX", "XRP", "XLM", "SOL", "UNI", "LINK", "SHIB"]
FINAL = {"XLM", "SOL", "UNI", "LINK", "SHIB"}


def get(url, cache, name):
    f = cache / name
    if not f.exists():
        f.write_bytes(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=90).read())
        time.sleep(0.4)
    return json.loads(f.read_text())["result"]


def main(cache):
    cache.mkdir(parents=True, exist_ok=True)
    out = {}
    for c in COINS:
        s = f"PF_{'XBT' if c == 'BTC' else c}USD"
        r = {}
        for kind in ("long-short-info", "top-traders"):
            res = get(f"https://futures.kraken.com/api/charts/v1/analytics/{s}/{kind}?interval=86400&since=1672531200", cache, f"{kind}_{c}.json")
            days = pd.to_datetime(res["timestamp"], unit="s")
            full = pd.date_range(days.min(), days.max(), freq="D")
            r[kind] = {"first": str(days.min().date()), "last": str(days.max().date()), "days": len(days), "missing": len(full.difference(days))}
            if c not in FINAL:
                data = res["data"] if kind == "long-short-info" else res["data"]["top20Percent"]
                n = np.array(data["longCount"], dtype=float) + np.array(data["shortCount"], dtype=float)
                r[kind].update({"median_accounts": float(np.median(n)), "days_under_100": int((n < 100).sum())})
        out[c] = r
    (HERE / "c09_positioning.json").write_text(json.dumps(out, indent=1))
    for c, r in out.items():
        print(c, r)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
