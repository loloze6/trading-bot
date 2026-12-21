"""Does Deribit's hourly funding say what Kraken's says? (session D, night 2026-12-18; record:
runs/NIGHT_20261218_DATA_SOURCES_RUN.md.) Deribit's BTC and ETH perpetual funding is public from 2019-04-30 (BTC),
eight months before Binance's archive: a candidate stand-in for BTC and ETH in the choose years.

  VENV_PYTHON -I strategy_designer_v2/steps_cards/runs/night_20261218/data_sources/deribit_funding.py CACHE_DIR

Deribit: https://www.deribit.com/api/v2/public/get_funding_rate_history?instrument_name=<COIN>-PERPETUAL (no key;
`interest_1h`, the funding of the hour ending at `timestamp`), fetched month by month.
Kraken: trading-bot/local_data/krakenfutures_<COIN>USD_funding_1h.csv, its own rows from 2025-12-10 09:00 (the rate
of the hour starting at its stamp).
Compared on 8-hour sums (as the Binance and Gate comparisons) and on daily sums; rule fixed before computing: poor
when the 8-hour correlation is below 0.3 or the signs agree on less than 60 %.
Why this cannot leak: it compares two histories after the fact; no decision reads it.
Writes deribit_funding.json beside this script.
"""
import json, sys, time, urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
LOCAL = REPO / "trading-bot/local_data"
KRAKEN_FIRST = pd.Timestamp("2025-12-10 09:00")


def deribit(coin, cache):
    f = cache / f"deribit_{coin}.json"
    if not f.exists():
        rows = []
        t = KRAKEN_FIRST - pd.Timedelta(days=1)
        while t < pd.Timestamp("2026-12-01"):
            a, b = int(t.timestamp() * 1000), int((t + pd.Timedelta(days=20)).timestamp() * 1000)
            u = f"https://www.deribit.com/api/v2/public/get_funding_rate_history?instrument_name={coin}-PERPETUAL&start_timestamp={a}&end_timestamp={b}"
            rows += json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read())["result"]
            t += pd.Timedelta(days=20)
            time.sleep(0.3)
        f.write_text(json.dumps(rows))
    d = pd.DataFrame(json.loads(f.read_text())).drop_duplicates("timestamp")
    # interest_1h at `timestamp` is the hour that ends there: stamp it at the hour's start, as Kraken's
    d["t"] = pd.to_datetime(d["timestamp"], unit="ms").dt.floor("h") - pd.Timedelta(hours=1)
    return d.set_index("t")["interest_1h"].astype(float).sort_index()


def main(cache):
    cache.mkdir(parents=True, exist_ok=True)
    rows = []
    for coin in ("BTC", "ETH"):
        k = pd.read_csv(LOCAL / f"krakenfutures_{coin}USD_funding_1h.csv", usecols=["timestamp", "funding_rate"])
        k["timestamp"] = pd.to_datetime(k["timestamp"])
        k = k[k["timestamp"] >= KRAKEN_FIRST].set_index("timestamp")["funding_rate"]
        d = deribit(coin, cache)
        j = pd.concat([k.rename("kraken"), d.rename("deribit")], axis=1, sort=True).dropna()
        p8 = j.groupby(j.index.floor("8h")).agg(["sum", "count"])
        p8 = p8[(p8[("kraken", "count")] == 8) & (p8[("deribit", "count")] == 8)]
        a, b = p8[("kraken", "sum")], p8[("deribit", "sum")]
        dd = j.groupby(j.index.normalize()).sum()
        sign = float((np.sign(a) == np.sign(b)).mean())
        corr = float(a.corr(b))
        rows.append({"coin": coin, "periods_8h": len(p8), "kraken_mean_bp_8h": round(1e4 * a.mean(), 3), "deribit_mean_bp_8h": round(1e4 * b.mean(), 3),
                     "sign_agreement": round(sign, 3), "correlation": round(corr, 3),
                     "daily_correlation": round(float(dd["kraken"].corr(dd["deribit"])), 3), "poor_stand_in": bool(corr < 0.3 or sign < 0.6)})
    out = {"rule": "poor stand-in: 8-hour correlation < 0.3 or sign agreement < 60 %", "coins": rows}
    (HERE / "deribit_funding.json").write_text(json.dumps(out, indent=1))
    print(pd.DataFrame(rows).to_string(index=False))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
