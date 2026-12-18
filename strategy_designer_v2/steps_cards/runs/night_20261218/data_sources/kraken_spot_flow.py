"""Does Kraken SPOT's buy share say what the Kraken PERPETUAL's says? (session D, night 2026-12-18; record:
runs/NIGHT_20261218_DATA_SOURCES_RUN.md.) Kraken spot's trades carry their side from each pair's first day (BTC
2013): if the same venue's spot traders lean like its perpetual traders, spot is the flow history of the choose
years; other venues do not stand in (Binance spot 0.10, Binance perpetual 0.175 median correlation).

  VENV_PYTHON -I strategy_designer_v2/steps_cards/runs/night_20261218/data_sources/kraken_spot_flow.py CACHE_DIR

A sample, not the whole history (a full fetch is about 135 hours, the map): 4 non-final coins of middle size (ADA,
DOT, LTC, XRP), 61 days, 2026-09-01 to 2026-10-31 UTC.
Spot: https://api.kraken.com/0/public/Trades?pair=<PAIR>&since=... (no key; each trade [price, volume, time, b|s,
...], `b` = the buyer took liquidity), paged with `last`, about one call a second; a day's buy share = buy volume /
all volume.
Perpetual: trading-bot/local_data/krakenfutures_<COIN>USD_analytics_1d.csv (perp_buy_volume, perp_sell_volume).
Per coin: the correlation of the daily shares, of their changes, and how often both lean the same way.
The rule, fixed before computing (the night before's): poor stand-in when the correlation is below 0.3 or the same
lean is below 60 %. With 61 days a correlation is known to about +/- 0.25: a sample to decide whether the full
fetch is worth it, not a final measure.
Why this cannot leak: it compares two histories after the fact; no decision reads it.
Writes kraken_spot_flow.json beside this script.
"""
import json, sys, time, urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
LOCAL = REPO / "trading-bot/local_data"
PAIRS = {"ADA": "ADAUSD", "DOT": "DOTUSD", "LTC": "XLTCZUSD", "XRP": "XXRPZUSD"}
T0, T1 = pd.Timestamp("2026-09-01"), pd.Timestamp("2026-11-01")


def spot_days(coin, cache):
    f = cache / f"spot_{coin}.json"
    if f.exists():
        return pd.read_json(f, typ="series")
    since, buy, vol = str(int(T0.timestamp())), {}, {}
    while True:
        u = f"https://api.kraken.com/0/public/Trades?pair={PAIRS[coin]}&since={since}&count=1000"
        r = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read())
        if r.get("error"):
            time.sleep(5)
            continue
        res = r["result"]
        last = res.pop("last")
        trades = next(iter(res.values()))
        done = False
        for p, v, t, side, *_ in trades:
            ts = pd.Timestamp(float(t), unit="s")
            if ts >= T1:
                done = True
                break
            d = ts.normalize()
            vol[d] = vol.get(d, 0.0) + float(v)
            if side == "b":
                buy[d] = buy.get(d, 0.0) + float(v)
        if done or not trades or last == since:
            break
        since = last
        time.sleep(1.1)
    s = pd.Series({d: buy.get(d, 0.0) / vol[d] for d in vol if vol[d] > 0}).sort_index()
    s.to_json(f)
    return s


def main(cache):
    cache.mkdir(parents=True, exist_ok=True)
    rows = []
    for coin in PAIRS:
        sp = spot_days(coin, cache).rename("spot")
        sp.index = pd.to_datetime(sp.index)
        k = pd.read_csv(LOCAL / f"krakenfutures_{coin}USD_analytics_1d.csv", usecols=["timestamp", "perp_buy_volume", "perp_sell_volume"])
        k["day"] = pd.to_datetime(k["timestamp"]).dt.normalize()
        k = k.set_index("day")
        pp = (k["perp_buy_volume"] / (k["perp_buy_volume"] + k["perp_sell_volume"])).rename("perp")
        j = pd.concat([sp, pp], axis=1, sort=True).dropna()
        j = j[(j.index >= T0) & (j.index < T1)]
        c = float(j["spot"].corr(j["perp"]))
        dc = float(j.diff().dropna().corr().iloc[0, 1])
        lean = float(((j["spot"] > 0.5) == (j["perp"] > 0.5)).mean())
        rows.append({"coin": coin, "days": len(j), "correlation": round(c, 3), "change_correlation": round(dc, 3),
                     "same_lean": round(lean, 3), "spot_share_mean": round(float(j["spot"].mean()), 4),
                     "perp_share_mean": round(float(j["perp"].mean()), 4), "poor_stand_in": bool(c < 0.3 or lean < 0.6)})
    out = {"rule": "poor stand-in: daily correlation < 0.3 or same lean < 60 % (61 days: a sample)", "coins": rows,
           "poor": [r["coin"] for r in rows if r["poor_stand_in"]]}
    (HERE / "kraken_spot_flow.json").write_text(json.dumps(out, indent=1))
    print(pd.DataFrame(rows).to_string(index=False))
    print("poor:", out["poor"])


if __name__ == "__main__":
    main(Path(sys.argv[1]))
