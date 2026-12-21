"""Card #8, the perpetual's premium over the coin's spot price (basis), on our venue (session D, 2026-12-21; record:
runs/D1221_DATA_CARDS_RUN.md).
THE RULES (fixed before measuring):
  B1 coverage, 24 coins (dates and counts only for the final five): Kraken Futures' daily mark-price and index (spot)
     candles of each perpetual (charts `mark`, `spot`, 1d): first and last day, days missing between them.
  B2 revisions, the 7 coins whose hourly mark and index candles were fetched 2026-12-18 (BTC, ETH, LTC, DOT, XRP, ADA,
     DOGE; session D's cross-venue cache): the same hours fetched again now; an hour revised when a close differs by
     more than 1e-9 of it.
  B3 resolution: the analytics `future-basis` (daily, 19 non-final coins, 2025-12 to 2026-11): the share of days whose
     value is exactly 0.0000 or a multiple of 0.0001 (rounded to 0.01 %), against the basis from the candles.
Why this cannot leak: it reads histories after the fact; no decision reads it. Writes c08_basis.json.
  VENV_PYTHON -I .../c08_basis.py CACHE_DIR OLD_CACHE_DIR"""
import json, sys, time, urllib.request
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent
COINS = ["AAVE", "ADA", "ALGO", "ATOM", "AVAX", "BCH", "BTC", "CRV", "DOGE", "DOT", "ETH", "FIL", "GRT", "INJ", "LDO",
         "LTC", "NEAR", "TRX", "XRP", "XLM", "SOL", "UNI", "LINK", "SHIB"]
FINAL = {"XLM", "SOL", "UNI", "LINK", "SHIB"}
sym = lambda c: f"PF_{'XBT' if c == 'BTC' else c}USD"


def get(url, cache, name):
    f = cache / name
    if not f.exists():
        f.write_bytes(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=90).read())
        time.sleep(0.4)
    return json.loads(f.read_text())


def main(cache, old):
    cache.mkdir(parents=True, exist_ok=True)
    out = {"coverage": {}, "revisions": {}, "resolution": {}}
    for c in COINS:
        r = {}
        for kind in ("mark", "spot"):
            k = get(f"https://futures.kraken.com/api/charts/v1/{kind}/{sym(c)}/1d?from=1640995200&to=1797465600", cache, f"d_{c}_{kind}.json")
            days = pd.to_datetime([x["time"] for x in k.get("candles", [])], unit="ms")
            full = pd.date_range(days.min(), days.max(), freq="D")
            r[kind] = {"first": str(days.min().date()), "last": str(days.max().date()), "days": len(days), "missing": len(full.difference(days)),
                       "more_candles": k.get("more_candles")}
        out["coverage"][c] = r
    for f in sorted(old.glob("kc_*_mark_*.json")):
        c, frm = f.name.split("_")[1], f.name.split("_")[3].split(".")[0]
        for kind in ("mark", "spot"):
            o = json.loads((old / f"kc_{c}_{kind}_{frm}.json").read_text()).get("candles", [])
            to = int(frm) + 1900 * 3600
            n = get(f"https://futures.kraken.com/api/charts/v1/{kind}/{sym(c)}/1h?from={frm}&to={to}", cache, f"h_{c}_{kind}_{frm}.json").get("candles", [])
            om = {x["time"]: float(x["close"]) for x in o}
            nm = {x["time"]: float(x["close"]) for x in n}
            common = set(om) & set(nm)
            ch = sum(1 for t in common if abs(om[t] - nm[t]) > 1e-9 * abs(om[t]))
            key = f"{c}_{kind}"
            prev = out["revisions"].get(key, [0, 0])
            out["revisions"][key] = [prev[0] + len(common), prev[1] + ch]
    for c in COINS:
        if c in FINAL:
            continue
        b = get(f"https://futures.kraken.com/api/charts/v1/analytics/{sym(c)}/future-basis?interval=86400&since=1765324800", cache, f"fb_{c}.json")["result"]
        v = np.array([float(x) for x in b["data"]["basis"]])
        out["resolution"][c] = {"days": len(v), "zero": int((v == 0).sum()), "distinct_values": int(len(set(v.round(6))))}
    (HERE / "c08_basis.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out["revisions"]))
    print(json.dumps(out["resolution"]))
    for c, r in out["coverage"].items():
        print(c, r["mark"]["first"], r["mark"]["missing"], r["spot"]["first"], r["spot"]["missing"], r["mark"]["more_candles"])


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
