"""Two series not measured yet, to test the reading "a series carries across venues when a trade profits from the
venues' difference": the perpetual's basis over the index (arbitraged: predicted to carry) and the day's change of
open interest (each venue's own positions: predicted not to carry, except through common shocks). (Session D, night
2026-12-18; record: runs/NIGHT_20261218_DATA_SOURCES_RUN.md.) Predictions written before computing.

  VENV_PYTHON -I .../cross_venue_oi_basis.py CACHE_DIR

Bitfinex: https://api-pub.bitfinex.com/v2/status/deriv/t<COIN>F0:USTF0/hist (no key; per minute: perpetual price
[2], spot price [3], open interest [17]); a day's basis = mean over its minutes of price / spot - 1; a day's OI =
its last value; OI change = log of today's over yesterday's.
Kraken: charts https://futures.kraken.com/api/charts/v1/{mark,spot}/PF_<COIN>USD/1h (no key; hourly closes); a
day's basis = mean over its hours of mark / spot - 1 (the analytics `future-basis` is rounded to 0.01 %, too coarse);
open interest: trading-bot/local_data/krakenfutures_<COIN>USD_analytics_1d.csv (the day's value).
Window 2026-01-01 to 2026-11-30; non-final coins with a Bitfinex perpetual before 2022: BTC, ETH, LTC, DOT, XRP,
ADA, DOGE. Per coin: correlation of the daily basis levels and of their changes; correlation and same-sign share of
the daily OI changes. The rule, as for the others: poor when the correlation is below 0.3 or the same sign below 60 %.
Why this cannot leak: it compares two histories after the fact; no decision reads it.
Writes cross_venue_oi_basis.json beside this script.
"""
import json, sys, time, urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
LOCAL = REPO / "trading-bot/local_data"
COINS = ["BTC", "ETH", "LTC", "DOT", "XRP", "ADA", "DOGE"]
T0, T1 = pd.Timestamp("2026-01-01"), pd.Timestamp("2026-12-01")


def get(url, cache, name):
    f = cache / name
    if not f.exists():
        for attempt in range(5):
            try:
                f.write_bytes(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read())
                break
            except Exception:
                time.sleep(10)
        time.sleep(1.6)
    return json.loads(f.read_text())


def bitfinex(coin, cache):
    rows, start, i = [], int(T0.timestamp() * 1000), 0
    while start < int(T1.timestamp() * 1000):
        r = get(f"https://api-pub.bitfinex.com/v2/status/deriv/t{coin}F0:USTF0/hist?sort=1&limit=5000&start={start}", cache, f"bd_{coin}_{i}.json")
        if not r or not isinstance(r[0], list):
            break
        rows += [(x[0], x[2], x[3], x[17]) for x in r]
        start, i = r[-1][0] + 1, i + 1
    d = pd.DataFrame(rows, columns=["ms", "perp", "spot", "oi"])
    d["day"] = pd.to_datetime(d["ms"], unit="ms").dt.normalize()
    d = d[(d["day"] >= T0) & (d["day"] < T1)]
    basis = (d["perp"] / d["spot"] - 1).groupby(d["day"]).mean()
    oi = d.dropna(subset=["oi"]).groupby("day")["oi"].last()
    return basis, oi


def kraken_basis(coin, cache):
    sym = f"PF_{'XBT' if coin == 'BTC' else coin}USD"
    out = {}
    for kind in ("mark", "spot"):
        c, frm = [], int(T0.timestamp())
        while frm < int(T1.timestamp()):
            to = min(frm + 1900 * 3600, int(T1.timestamp()))
            r = get(f"https://futures.kraken.com/api/charts/v1/{kind}/{sym}/1h?from={frm}&to={to}", cache, f"kc_{coin}_{kind}_{frm}.json")
            c += r.get("candles", [])
            frm = to
        s = pd.Series({pd.to_datetime(x["time"], unit="ms"): float(x["close"]) for x in c}).sort_index()
        out[kind] = s
    j = pd.concat(out, axis=1, sort=True).dropna()
    b = j["mark"] / j["spot"] - 1
    return b.groupby(b.index.normalize()).mean()


def main(cache):
    cache.mkdir(parents=True, exist_ok=True)
    rows = []
    for coin in COINS:
        bb, boi = bitfinex(coin, cache)
        kb = kraken_basis(coin, cache)
        k = pd.read_csv(LOCAL / f"krakenfutures_{coin}USD_analytics_1d.csv", usecols=["timestamp", "open_interest"])
        k["day"] = pd.to_datetime(k["timestamp"]).dt.normalize()
        koi = k.set_index("day")["open_interest"].dropna()
        b = pd.concat([bb.rename("bitfinex"), kb.rename("kraken")], axis=1, sort=True).dropna()
        o = np.log(pd.concat([boi.rename("bitfinex"), koi.rename("kraken")], axis=1, sort=True).dropna().replace(0, np.nan)).diff().dropna()
        o = o[(o["bitfinex"] != 0) & (o["kraken"] != 0)]
        rows.append({"coin": coin, "basis_days": len(b), "basis_correlation": round(float(b["bitfinex"].corr(b["kraken"])), 3),
                     "basis_change_correlation": round(float(b.diff().dropna().corr().iloc[0, 1]), 3),
                     "basis_same_sign": round(float((np.sign(b["bitfinex"]) == np.sign(b["kraken"])).mean()), 3),
                     "oi_days": len(o), "oi_change_correlation": round(float(o["bitfinex"].corr(o["kraken"])), 3),
                     "oi_change_same_sign": round(float((np.sign(o["bitfinex"]) == np.sign(o["kraken"])).mean()), 3)})
    df = pd.DataFrame(rows)
    out = {"predictions_written_before": {"basis": "carries (arbitraged)", "oi_change": "does not carry (each venue's positions)"},
           "rule": "poor: correlation < 0.3 or same sign < 60 %", "coins": rows,
           "basis_poor": [r["coin"] for r in rows if r["basis_correlation"] < 0.3 or r["basis_same_sign"] < 0.6],
           "oi_poor": [r["coin"] for r in rows if r["oi_change_correlation"] < 0.3 or r["oi_change_same_sign"] < 0.6]}
    (HERE / "cross_venue_oi_basis.json").write_text(json.dumps(out, indent=1))
    print(df.to_string(index=False))
    print("basis poor:", out["basis_poor"], "| OI change poor:", out["oi_poor"])


if __name__ == "__main__":
    main(Path(sys.argv[1]))
