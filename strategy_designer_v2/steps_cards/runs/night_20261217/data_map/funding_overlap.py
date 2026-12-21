"""How alike are Kraken's own funding rates and the Binance stand-in, coin by coin, on the months both exist (the
designer's condition 1 on the funding file, 2026-12-17; record: runs/NIGHT_20261217_DATA_MAP_RUN.md).

  VENV_PYTHON -I strategy_designer_v2/steps_cards/runs/night_20261217/data_map/funding_overlap.py

Kraken: local_data/krakenfutures_<COIN>USD_funding_1h.csv, its own rows (from 2025-12-10 09:00; a rate per hour).
Binance: live_preparation/funding/data/binance/<COIN>.csv.gz (the 25 portfolio coins, to 2026-11-30; its rate for its
interval, 8 h or 4 h, stamped at the settlement that ends the interval).
Compared at the same periods: for each Binance settlement T with interval h, Binance's rate against the sum of Kraken's
hourly rates over [T - h, T) (the hours that interval covers; a period with a missing Kraken hour is left out). Per
coin: the count of periods, each source's mean (basis points per 8 hours), the share of periods whose signs agree
(both > 0, both < 0, or both 0), the correlation. Also on daily sums.
The rule, fixed before computing: a coin is a poor stand-in when the correlation of the periods is below 0.3 or the
signs agree on less than 60 % of them. Writes funding_overlap.json beside this script. The final coins are not in the
25 (never read).
Why this cannot leak: it compares two histories after the fact; no decision reads it.
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
LOCAL = REPO / "trading-bot/local_data"
BIN = REPO / "live_preparation/funding/data/binance"
KRAKEN_FIRST = pd.Timestamp("2025-12-10 09:00")       # the first row Kraken still served on 2026-12-17


def main():
    rows = []
    for f in sorted(BIN.glob("*.csv.gz")):
        coin = f.name.split(".")[0]
        kf = LOCAL / f"krakenfutures_{coin}USD_funding_1h.csv"
        if not kf.exists():
            continue
        k = pd.read_csv(kf, usecols=["timestamp", "funding_rate"])
        k["timestamp"] = pd.to_datetime(k["timestamp"])
        k = k[k["timestamp"] >= KRAKEN_FIRST].set_index("timestamp")["funding_rate"]
        b = pd.read_csv(f)
        b["timestamp"] = pd.to_datetime(b["time_utc"]).dt.tz_localize(None)
        b["hours"] = pd.to_numeric(b.get("interval_hours", 8), errors="coerce").fillna(8)
        b = b[(b["timestamp"] > KRAKEN_FIRST + pd.Timedelta(hours=8)) & (b["timestamp"] <= k.index.max())]
        pairs = []
        for t, r, h in zip(b["timestamp"], b["rate"], b["hours"]):
            hrs = pd.date_range(t - pd.Timedelta(hours=int(h)), periods=int(h), freq="h")
            kv = k.reindex(hrs)
            if kv.notna().all():
                pairs.append((t, float(r) * 8 / h, float(kv.sum()) * 8 / h))   # both per 8 hours
        if len(pairs) < 30:
            continue
        p = pd.DataFrame(pairs, columns=["t", "binance", "kraken"]).set_index("t")
        sign = float((np.sign(p["binance"]) == np.sign(p["kraken"])).mean())
        corr = float(p["binance"].corr(p["kraken"]))
        d = p.groupby(p.index.normalize()).sum()
        poor = corr < 0.3 or sign < 0.6
        rows.append({"coin": coin, "periods": len(p), "from": str(p.index.min().date()), "to": str(p.index.max().date()),
                     "kraken_mean_bp_8h": round(1e4 * p["kraken"].mean(), 3),
                     "binance_mean_bp_8h": round(1e4 * p["binance"].mean(), 3),
                     "sign_agreement": round(sign, 3), "correlation": round(corr, 3),
                     "daily_correlation": round(float(d["binance"].corr(d["kraken"])), 3),
                     "poor_stand_in": bool(poor)})
    out = {"rule": "poor stand-in: correlation of the 8-hour periods < 0.3 or sign agreement < 60 %", "coins": rows,
           "poor": [r["coin"] for r in rows if r["poor_stand_in"]]}
    (HERE / "funding_overlap.json").write_text(json.dumps(out, indent=1))
    print(pd.DataFrame(rows).to_string(index=False))
    print("poor:", out["poor"])


if __name__ == "__main__":
    main()
