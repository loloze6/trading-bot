"""Does another venue's PERPETUAL buy share say what Kraken's perpetual's says? (session D, night 2026-12-18; record:
runs/NIGHT_20261218_DATA_SOURCES_RUN.md, stage 3.) The night before compared Binance SPOT's taker-buy share with the
Kraken perpetual's (median daily correlation 0.10); this compares Binance's USD-M PERPETUAL, whose daily bars carry
the taker-buy volume and reach back to 2019-09 (BTC), i.e. into the choose years.

  VENV_PYTHON -I strategy_designer_v2/steps_cards/runs/night_20261218/data_sources/perp_flow_stand_in.py CACHE_DIR

Kraken: trading-bot/local_data/krakenfutures_<COIN>USD_analytics_1d.csv (perp_buy_volume, perp_sell_volume: the
venue's own aggressor volumes per UTC day, from its analytics `cvd`; the PF_ perpetual from 2022-03).
Binance: https://data.binance.vision/data/futures/um/monthly/klines/<COIN>USDT/1d/<COIN>USDT-1d-YYYY-MM.zip (no key;
columns: open time, ..., volume (6th), ..., taker buy base volume (10th)), fetched once into CACHE_DIR.
Per coin, on the days both exist: share = buy / (buy + sell) on Kraken, taker buy / volume on Binance; the
correlation of the daily shares, of their day-to-day changes, and how often both lean the same way (both above 0.5
or both below). Days with zero volume on either side left out.
The rule, the night before's, fixed before computing: poor stand-in when the correlation is below 0.3 or the same
lean is below 60 %. The 19 non-final coins only (XLM, SOL, UNI, LINK, SHIB never read).
Why this cannot leak: it compares two histories after the fact; no decision reads it.
Writes perp_flow_stand_in.json beside this script.
"""
import io, json, sys, time, urllib.error, urllib.request, zipfile
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
LOCAL = REPO / "trading-bot/local_data"
COINS = ["AAVE", "ADA", "ALGO", "ATOM", "AVAX", "BCH", "BTC", "CRV", "DOGE", "DOT", "ETH", "FIL", "GRT", "INJ", "LDO",
         "LTC", "NEAR", "TRX", "XRP"]
MONTHS = [f"{y}-{m:02d}" for y in range(2019, 2027) for m in range(1, 13) if "2019-09" <= f"{y}-{m:02d}" <= "2026-11"]


def binance(coin, cache):
    rows = []
    for m in MONTHS:
        f = cache / f"bum_{coin}_{m}.zip"
        miss = cache / f"bum_{coin}_{m}.missing"
        if miss.exists():
            continue
        if not f.exists():
            u = f"https://data.binance.vision/data/futures/um/monthly/klines/{coin}USDT/1d/{coin}USDT-1d-{m}.zip"
            try:
                b = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read()
            except urllib.error.HTTPError:
                miss.write_text("")
                continue
            f.write_bytes(b)
            time.sleep(0.1)
        with zipfile.ZipFile(f) as z:
            txt = z.read(z.namelist()[0]).decode()
        for line in txt.splitlines():
            p = line.split(",")
            if not p[0].isdigit():
                continue                                    # a header row (files from 2022 on)
            rows.append((int(p[0]), float(p[5]), float(p[9])))
    d = pd.DataFrame(rows, columns=["ot", "vol", "tbuy"]).drop_duplicates("ot")
    ot = d["ot"].where(d["ot"] < 1e14, d["ot"] // 1000)     # microseconds in the newest files
    d["day"] = pd.to_datetime(ot, unit="ms").dt.normalize()
    return d.set_index("day").sort_index()


def main(cache):
    cache.mkdir(parents=True, exist_ok=True)
    rows = []
    for coin in COINS:
        k = pd.read_csv(LOCAL / f"krakenfutures_{coin}USD_analytics_1d.csv", usecols=["timestamp", "perp_buy_volume", "perp_sell_volume"])
        k["day"] = pd.to_datetime(k["timestamp"]).dt.normalize()
        k = k.set_index("day")
        k = k[(k["perp_buy_volume"] > 0) & (k["perp_sell_volume"] > 0)]
        ks = k["perp_buy_volume"] / (k["perp_buy_volume"] + k["perp_sell_volume"])
        b = binance(coin, cache)
        b = b[b["vol"] > 0]
        bs = b["tbuy"] / b["vol"]
        j = pd.concat([ks.rename("kraken"), bs.rename("binance")], axis=1).dropna()
        corr = float(j["kraken"].corr(j["binance"]))
        dcorr = float(j.diff().dropna().corr().iloc[0, 1])
        lean = float(((j["kraken"] > 0.5) == (j["binance"] > 0.5)).mean())
        rows.append({"coin": coin, "days": len(j), "from": str(j.index.min().date()), "binance_first_day": str(b.index.min().date()),
                     "correlation": round(corr, 3), "change_correlation": round(dcorr, 3), "same_lean": round(lean, 3),
                     "kraken_share_mean": round(float(j["kraken"].mean()), 4), "binance_share_mean": round(float(j["binance"].mean()), 4),
                     "poor_stand_in": bool(corr < 0.3 or lean < 0.6)})
    out = {"rule": "poor stand-in: daily correlation < 0.3 or same lean < 60 %", "coins": rows,
           "median_correlation": float(np.median([r["correlation"] for r in rows])),
           "poor": [r["coin"] for r in rows if r["poor_stand_in"]]}
    (HERE / "perp_flow_stand_in.json").write_text(json.dumps(out, indent=1))
    print(pd.DataFrame(rows).to_string(index=False))
    print("median correlation", round(out["median_correlation"], 3), "poor:", out["poor"])


if __name__ == "__main__":
    main(Path(sys.argv[1]))
