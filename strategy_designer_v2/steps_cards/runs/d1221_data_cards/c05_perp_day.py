"""Cards #5, #6, #7 (takers' buying against selling, positions open, positions closed by force on our perpetual):
coverage and revisions of the venue's own daily values (session D, 2026-12-21; record: runs/D1221_DATA_CARDS_RUN.md).
Stored: trading-bot/local_data/krakenfutures_<COIN>USD_analytics_1d.csv (perp_buy_volume, perp_sell_volume,
liquidation_volume, open_interest; fetched 2026-12-17/18 from Kraken Futures analytics, daily buckets).
THE RULES (fixed before measuring):
  P1 coverage, 24 coins (dates and counts only for the five final coins): per column, the first and last day with a
     value, the days missing between them, the days at exactly 0.
  P2 revisions, 19 non-final coins: each stored day against a new call (analytics `cvd`, `liquidation-volume`,
     `open-interest`, interval 86400, since 2022-01-01; the day's buy and sell volume, liquidations, and the open
     interest bucket's close): revised when they differ by more than 1e-6 of the stored value (and 1e-9 absolute).
Why this cannot leak: it compares histories after the fact; no decision reads it. Writes c05_perp_day.json.
  VENV_PYTHON -I .../c05_perp_day.py CACHE_DIR"""
import json, sys, time, urllib.request
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent
LOCAL = HERE.parents[3] / "trading-bot/local_data"
COINS = ["AAVE", "ADA", "ALGO", "ATOM", "AVAX", "BCH", "BTC", "CRV", "DOGE", "DOT", "ETH", "FIL", "GRT", "INJ", "LDO",
         "LTC", "NEAR", "TRX", "XRP", "XLM", "SOL", "UNI", "LINK", "SHIB"]
FINAL = {"XLM", "SOL", "UNI", "LINK", "SHIB"}
COLS = ["perp_buy_volume", "perp_sell_volume", "liquidation_volume", "open_interest"]
SINCE = 1640995200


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
        d = pd.read_csv(LOCAL / f"krakenfutures_{c}USD_analytics_1d.csv")
        d["day"] = pd.to_datetime(d["timestamp"])
        d = d.set_index("day")
        r = {}
        for col in COLS:
            s = d[col].dropna()
            full = pd.date_range(s.index.min(), s.index.max(), freq="D")
            r[col] = {"first": str(s.index.min().date()), "last": str(s.index.max().date()), "days": len(s),
                      "missing": len(full.difference(s.index)), "zero_days": int((s == 0).sum())}
        if c not in FINAL:
            sym = f"PF_{'XBT' if c == 'BTC' else c}USD"
            base = f"https://futures.kraken.com/api/charts/v1/analytics/{sym}"
            cvd = get(f"{base}/cvd?interval=86400&since={SINCE}", cache, f"cvd_{c}.json")
            liq = get(f"{base}/liquidation-volume?interval=86400&since={SINCE}", cache, f"liq_{c}.json")
            oi = get(f"{base}/open-interest?interval=86400&since={SINCE}", cache, f"oi_{c}.json")
            new = {}
            ts = lambda res: [pd.Timestamp(t, unit="s") for t in res["timestamp"]]
            new["perp_buy_volume"] = pd.Series([float(x) for x in cvd["data"]["buy_volume"]], index=ts(cvd))
            new["perp_sell_volume"] = pd.Series([float(x) for x in cvd["data"]["sell_volume"]], index=ts(cvd))
            new["liquidation_volume"] = pd.Series([float(x) for x in liq["data"]], index=ts(liq))
            new["open_interest"] = pd.Series([float(x[3]) if isinstance(x, list) and len(x) == 4 else np.nan for x in oi["data"]], index=ts(oi))
            for col in COLS:
                s = d[col].dropna()
                n = new[col].dropna()
                n = n[n.index < pd.Timestamp("2026-12-17")]
                common = s.index.intersection(n.index)
                diff = np.abs(s[common] - n[common])
                ch = diff > np.maximum(1e-6 * np.abs(s[common]), 1e-9)
                r[col].update({"rev_compared": len(common), "rev_changed": int(ch.sum()),
                               "rev_changed_days": sorted({str(x.date()) for x in common[ch.values]})[:10]})
        out[c] = r
    (HERE / "c05_perp_day.json").write_text(json.dumps(out, indent=1))
    for c, r in out.items():
        print(c, {k: (v["first"], v["missing"], v["zero_days"], v.get("rev_compared"), v.get("rev_changed"), v.get("rev_changed_days")) for k, v in r.items()})


if __name__ == "__main__":
    main(Path(sys.argv[1]))
