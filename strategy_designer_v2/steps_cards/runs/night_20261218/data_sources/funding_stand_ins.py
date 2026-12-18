"""Do other venues' funding rates say what Kraken's own says, coin by coin, on the year both exist? (session D,
night 2026-12-18; record: runs/NIGHT_20261218_DATA_SOURCES_RUN.md, stage 3.)

  VENV_PYTHON -I strategy_designer_v2/steps_cards/runs/night_20261218/data_sources/funding_stand_ins.py CACHE_DIR

Kraken: trading-bot/local_data/krakenfutures_<COIN>USD_funding_1h.csv, its own rows only (from 2025-12-10 09:00; a
rate per hour, stamped at the hour it applies from).
Gate: https://download.gatedata.org/futures_usdt/funding_applies/YYYYMM/<COIN>_USDT-YYYYMM.csv.gz (no key; rows
`timestamp,rate`, the rate settled at that time for the interval that ends there; some stamps are 1 s after the
hour, floored to it), fetched once into CACHE_DIR.
Compared as the night before compared Binance (runs/night_20261217/data_map/funding_overlap.py): for each Gate
settlement T, its interval h = T minus the previous settlement; Gate's rate against the sum of Kraken's hourly rates
over [T - h, T); both scaled to 8 hours; a period with a missing Kraken hour is left out. Also daily sums.
The rule, the night before's, fixed before computing: poor stand-in when the correlation of the periods is below 0.3
or the signs agree on less than 60 %. The 19 non-final coins only: the five final coins (XLM, SOL, UNI, LINK, SHIB)
are never read.
Why this cannot leak: it compares two histories after the fact; no decision reads it.
Writes funding_stand_ins.json beside this script.
"""
import gzip, io, json, sys, time, urllib.error, urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
LOCAL = REPO / "trading-bot/local_data"
KRAKEN_FIRST = pd.Timestamp("2025-12-10 09:00")
COINS = ["AAVE", "ADA", "ALGO", "ATOM", "AVAX", "BCH", "BTC", "CRV", "DOGE", "DOT", "ETH", "FIL", "GRT", "INJ", "LDO",
         "LTC", "NEAR", "TRX", "XRP"]
MONTHS = [f"{y}{m:02d}" for y, m in [(2025, 12)] + [(2026, m) for m in range(1, 13)]]


def gate(coin, cache):
    parts = []
    for m in MONTHS:
        f = cache / f"gate_{coin}_{m}.csv.gz"
        if not f.exists():
            u = f"https://download.gatedata.org/futures_usdt/funding_applies/{m}/{coin}_USDT-{m}.csv.gz"
            try:
                b = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read()
            except urllib.error.HTTPError:
                continue
            f.write_bytes(b)
            time.sleep(0.2)
        t = pd.read_csv(io.BytesIO(gzip.decompress(f.read_bytes())), header=None, names=["ts", "rate"])
        parts.append(t)
    g = pd.concat(parts).drop_duplicates("ts").sort_values("ts")
    g["t"] = pd.to_datetime(g["ts"], unit="s").dt.floor("h")   # some settlements are stamped 1 s after the hour
    return g.set_index("t")["rate"].astype(float)


def main(cache):
    cache.mkdir(parents=True, exist_ok=True)
    rows = []
    for coin in COINS:
        k = pd.read_csv(LOCAL / f"krakenfutures_{coin}USD_funding_1h.csv", usecols=["timestamp", "funding_rate"])
        k["timestamp"] = pd.to_datetime(k["timestamp"])
        k = k[k["timestamp"] >= KRAKEN_FIRST].set_index("timestamp")["funding_rate"]
        g = gate(coin, cache)
        g = g[(g.index > KRAKEN_FIRST + pd.Timedelta(hours=8)) & (g.index <= k.index.max())]
        prev = g.index.to_series().shift(1)
        pairs = []
        for t, r, p in zip(g.index, g.values, prev.values):
            if pd.isna(p):
                continue
            h = int(round((t - pd.Timestamp(p)).total_seconds() / 3600))
            if h <= 0 or h > 8:
                continue
            kv = k.reindex(pd.date_range(t - pd.Timedelta(hours=h), periods=h, freq="h"))
            if kv.notna().all():
                pairs.append((t, r * 8 / h, float(kv.sum()) * 8 / h, h))
        p = pd.DataFrame(pairs, columns=["t", "gate", "kraken", "h"]).set_index("t")
        sign = float((np.sign(p["gate"]) == np.sign(p["kraken"])).mean())
        corr = float(p["gate"].corr(p["kraken"]))
        d = p.groupby(p.index.normalize())[["gate", "kraken"]].sum()
        rows.append({"coin": coin, "periods": len(p), "interval_hours": sorted(p["h"].unique().tolist()),
                     "from": str(p.index.min().date()), "to": str(p.index.max().date()),
                     "kraken_mean_bp_8h": round(1e4 * p["kraken"].mean(), 3), "gate_mean_bp_8h": round(1e4 * p["gate"].mean(), 3),
                     "sign_agreement": round(sign, 3), "correlation": round(corr, 3),
                     "daily_correlation": round(float(d["gate"].corr(d["kraken"])), 3),
                     "poor_stand_in": bool(corr < 0.3 or sign < 0.6)})
    out = {"rule": "poor stand-in: correlation of the periods < 0.3 or sign agreement < 60 %", "coins": rows,
           "poor": [r["coin"] for r in rows if r["poor_stand_in"]]}
    (HERE / "funding_stand_ins.json").write_text(json.dumps(out, indent=1))
    print(pd.DataFrame(rows).drop(columns=["from", "to"]).to_string(index=False))
    print("poor:", out["poor"])


if __name__ == "__main__":
    main(Path(sys.argv[1]))
