"""Do Bitfinex's margin positions move with the positioning of Kraken's perpetual traders? (session D, night
2026-12-18; record: runs/NIGHT_20261218_DATA_SOURCES_RUN.md.) Bitfinex's margin longs and shorts reach back to
2016-11 (BTC, ETH, LTC): the only free positioning series in the choose years. Before it can stand in for our
market, it is compared with Kraken Futures' own on the years both exist.

  VENV_PYTHON -I strategy_designer_v2/steps_cards/runs/night_20261218/data_sources/bitfinex_positions.py CACHE_DIR

Bitfinex: https://api-pub.bitfinex.com/v2/stats1/pos.size:1h:t<PAIR>:{long,short}/hist (no key; the size of margin
positions open, in coins, each hour); a day's value = its last hourly value; long share = long / (long + short).
Kraken: https://futures.kraken.com/api/charts/v1/analytics/PF_<COIN>USD/long-short-info?interval=86400 (no key; per
day the share of accounts long, `longPercent`), from 2023-05-31.
Per coin, on the days both exist: the correlation of the two long shares, of their day-to-day changes, and how often
the changes have the same sign (days with no change on either side left out).
The rule, fixed before computing: poor stand-in when the correlation of the changes is below 0.3 or the changes
agree in sign on less than 60 % of days. The non-final coins Bitfinex covers only (XLM, SOL, UNI, LINK, SHIB never
read).
Why this cannot leak: it compares two histories after the fact; no decision reads it.
Writes bitfinex_positions.json beside this script.
"""
import json, sys, time, urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
PAIRS = {"ADA": "ADAUSD", "ALGO": "ALGUSD", "AVAX": "AVAX:USD", "BCH": "BCHN:USD", "BTC": "BTCUSD", "DOGE": "DOGE:USD",
         "DOT": "DOTUSD", "ETH": "ETHUSD", "FIL": "FILUSD", "LTC": "LTCUSD", "TRX": "TRXUSD", "XRP": "XRPUSD"}
KRAKEN = {"BTC": "XBT"}
START = 1685491200000                                   # 2023-05-31, Kraken's first long/short day


def get(url, cache, name):
    f = cache / name
    if not f.exists():
        f.write_bytes(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read())
        time.sleep(1.5)
    return json.loads(f.read_text())


def bitfinex(coin, side, cache):
    rows, start = [], START
    for i in range(8):
        r = get(f"https://api-pub.bitfinex.com/v2/stats1/pos.size:1h:t{PAIRS[coin]}:{side}/hist?sort=1&limit=10000&start={start}",
                cache, f"bfx_{coin}_{side}_{i}.json")
        if not r:
            break
        rows += r
        start = r[-1][0] + 1
        if len(r) < 10000:
            break
    s = pd.Series({pd.to_datetime(t, unit="ms"): v for t, v in rows}).sort_index()
    return s.groupby(s.index.normalize()).last()


def main(cache):
    cache.mkdir(parents=True, exist_ok=True)
    out = []
    for coin in PAIRS:
        long_, short = bitfinex(coin, "long", cache), bitfinex(coin, "short", cache)
        b = (long_ / (long_ + short)).rename("bitfinex")
        k = get(f"https://futures.kraken.com/api/charts/v1/analytics/PF_{KRAKEN.get(coin, coin)}USD/long-short-info?interval=86400&since={START // 1000}",
                cache, f"kls_{coin}.json")["result"]
        ks = pd.Series([float(x) / 100 for x in k["data"]["longPercent"]], index=pd.to_datetime(k["timestamp"], unit="s").normalize(), name="kraken")
        j = pd.concat([b, ks], axis=1, sort=True).dropna()
        d = j.diff().dropna()
        d = d[(d["bitfinex"] != 0) & (d["kraken"] != 0)]
        cc = float(d["bitfinex"].corr(d["kraken"]))
        sign = float((np.sign(d["bitfinex"]) == np.sign(d["kraken"])).mean())
        out.append({"coin": coin, "days": len(j), "from": str(j.index.min().date()), "level_correlation": round(float(j["bitfinex"].corr(j["kraken"])), 3),
                    "change_correlation": round(cc, 3), "change_same_sign": round(sign, 3),
                    "bitfinex_long_share_mean": round(float(j["bitfinex"].mean()), 3), "kraken_long_share_mean": round(float(j["kraken"].mean()), 3),
                    "poor_stand_in": bool(cc < 0.3 or sign < 0.6)})
    res = {"rule": "poor stand-in: correlation of daily changes < 0.3 or same sign of changes < 60 %", "coins": out,
           "poor": [r["coin"] for r in out if r["poor_stand_in"]]}
    (HERE / "bitfinex_positions.json").write_text(json.dumps(res, indent=1))
    print(pd.DataFrame(out).to_string(index=False))
    print("poor:", res["poor"])


if __name__ == "__main__":
    main(Path(sys.argv[1]))
