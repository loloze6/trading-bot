"""F8 / topic 66 (the operator, 2026-12-07): what predicts how much rounding to Kraken units moves a coin's result? Per
coin, at given accounts (rule 5 weights, one multiplier to 20 % a year, 25 coins): the deviation = std(rounded return -
unrounded return) / std(unrounded return) on its held days; the share of held days rounded to 0; and the candidates:
units in a typical position (median of |position| / unit on held days), the unit's value (step x the median price), the
coin's yearly volatility, the median number of strategies holding. Writes rounding_by_coin.json here.

  VENV_PYTHON rounding_by_coin.py
"""
import json, math, sys
from pathlib import Path
import numpy as np, pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
DATA = STEPS.parents[1] / "trading-bot/local_data"
sys.path.insert(0, str(STEPS / "orchestration/combine/helper"))
import combine as cb
TARGET = 0.20 / math.sqrt(365)
v8 = json.loads((STEPS / "orchestration/combine/portfolios/v8/portfolio.json").read_text())
rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
steps = {r["coin"] + "USD": r["step"] for r in json.loads((HERE.parent / "f4_coin_choice/live_history.json").read_text())["coins"]}
R, P, W = {}, {}, {}
for b in v8["books"]:
    cr = cb.coin_returns(rows[b["key"]], "common")
    cr = cr[~cr.index.duplicated()]
    R[b["key"]], W[b["key"]] = cr.ret, b["weight"]
    P[b["key"]] = cr.groupby(level="coin").position.shift(1)
R = pd.DataFrame(R); P = pd.DataFrame(P).reindex(index=R.index, columns=R.columns).fillna(0); w = pd.Series(W)[R.columns]
n_hold = (P.abs() > 1e-9).sum(axis=1)
coins = R.index.get_level_values("coin")
price, vol = {}, {}
for c in coins.unique():
    d = pd.read_csv(DATA / f"kraken_{c}_1d.csv", usecols=["timestamp", "close"])
    d["day"] = pd.to_datetime(d.timestamp, format="ISO8601", utc=True).dt.tz_localize(None).dt.normalize()
    s = d.drop_duplicates("day").set_index("day").close.sort_index()
    price[c] = s.shift(1)
    vol[c] = s.pct_change().std() * math.sqrt(365)
prev = pd.Series([price[c].get(dy, np.nan) for dy, c in R.index], index=R.index)
unit = prev * coins.map(steps).to_numpy()
per = (R * w).sum(axis=1, min_count=1)
alloc = (P * w).sum(axis=1)
m = TARGET / per.dropna().groupby(level="day").mean().std()
per, alloc = per * m, alloc * m
out = {}
for acct in (100, 500):
    money = acct / 25
    units = np.round(alloc * money / unit)
    ratio = (units * unit / money) / alloc.where(alloc.abs() > 1e-12)
    rr = per * ratio.fillna(0)
    held = alloc.abs() > 1e-12
    rows_ = []
    for c in coins.unique():
        k = (coins == c) & held.to_numpy() & per.notna().to_numpy()
        if k.sum() < 50:
            continue
        dev = (rr[k] - per[k]).std() / per[k].std()
        rows_.append({"coin": c, "deviation": round(float(dev), 3), "rounded_to_0": round(float((units[k] == 0).mean()), 3),
                      "units_typical": round(float((alloc[k].abs() * money / unit[k]).median()), 2),
                      "unit_usd_median": round(float(unit[k].median()), 4), "coin_yearly_vol": round(vol[c], 3),
                      "strategies_holding_median": float(n_hold[k].median())})
    t = pd.DataFrame(rows_)
    corr = {x: round(float(np.corrcoef(np.log(t[x]) if x in ("units_typical", "unit_usd_median") else t[x], t.deviation)[0, 1]), 2)
            for x in ("units_typical", "unit_usd_median", "coin_yearly_vol", "strategies_holding_median")}
    out[f"{acct} USD"] = {"correlation_with_deviation": corr, "coins": t.sort_values("deviation").to_dict("records")}
(HERE / "rounding_by_coin.json").write_text(json.dumps(out, indent=1) + "\n")
for a, v in out.items():
    print(a, v["correlation_with_deviation"])
    for r in v["coins"]:
        print("  ", r)
