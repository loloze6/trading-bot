"""F8 / topic 66, the minimum order (the operator, 2026-12-07): the setups compared after rounding each coin's position
to whole Kraken units, at several accounts. Setups, all at 20 % a year before rounding:
- 0  rule 5 fixed weights, one multiplier;
- 1b the coin factors (active days) x the correlation factor;
- 4a the coin's money shared equally among the strategies holding, one multiplier.
Per coin-day: the coin's allocation a = sum of weight x position held at the previous close (x the setup's multipliers);
its money = account / 25; units = round(a x money / unit), the unit = Kraken's step x the coin's previous close; the
coin's return is scaled by (rounded a) / a (0 when rounded to 0). Steps: f4_coin_choice/live_history.json (Kraken
Futures, 2026-12-06); prices: the coins' daily files. Writes rounding.json here.

  VENV_PYTHON rounding.py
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
ACCOUNTS = [None, 100, 250, 500, 1000, 2000, 5000]
v8 = json.loads((STEPS / "orchestration/combine/portfolios/v8/portfolio.json").read_text())
rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
steps = {r["coin"] + "USD": r["step"] for r in json.loads((HERE.parent / "f4_coin_choice/live_history.json").read_text())["coins"]}
cf = json.loads((HERE / "coin_scaling_active.json").read_text())
coin_factor, corr = pd.Series(cf["coin_factor_active_by_coin"]), cf["correlation_factor"]
R, P, W = {}, {}, {}
for b in v8["books"]:
    cr = cb.coin_returns(rows[b["key"]], "common")
    cr = cr[~cr.index.duplicated()]
    R[b["key"]], W[b["key"]] = cr.ret, b["weight"]
    P[b["key"]] = cr.groupby(level="coin").position.shift(1)
R = pd.DataFrame(R); P = pd.DataFrame(P).reindex(index=R.index, columns=R.columns).fillna(0); w = pd.Series(W)[R.columns]
held = P.abs() > 1e-9; n = held.sum(axis=1)
weights = {"0 fixed weights": pd.DataFrame(1, index=R.index, columns=R.columns).mul(w, axis=1),
           "4a shared among holders": held.div(n.where(n > 0), axis=0).fillna(0)}
coins = R.index.get_level_values("coin")
price = {}
for c in coins.unique():
    d = pd.read_csv(DATA / f"kraken_{c}_1d.csv", usecols=["timestamp", "close"])
    d["day"] = pd.to_datetime(d.timestamp, format="ISO8601", utc=True).dt.tz_localize(None).dt.normalize()
    price[c] = d.drop_duplicates("day").set_index("day").close.sort_index().shift(1)        # the previous close
prev_close = pd.Series([price[c].get(dy, np.nan) for dy, c in R.index], index=R.index)
unit_usd = prev_close * coins.map(steps).to_numpy()


def measures(day):
    eq = (1 + day).cumprod()
    return {"sharpe": round(day.mean() / day.std() * math.sqrt(365), 3), "yearly_mean": round(day.mean() * 365, 4),
            "worst_fall": round(float((1 - eq / eq.cummax()).max()), 4)}


out = {}
for name, mult_kind in (("0 fixed weights", "one"), ("1b coin factors x correlation", "coin"), ("4a shared among holders", "one")):
    wts = weights["4a shared among holders" if name.startswith("4a") else "0 fixed weights"]
    per = (R * wts).sum(axis=1, min_count=1)
    alloc = (P * wts).sum(axis=1)
    if mult_kind == "coin":
        m = coin_factor.reindex(coins).fillna(coin_factor.median()).to_numpy() * corr
    else:
        m = TARGET / per.dropna().groupby(level="day").mean().std()
    per, alloc = per * m, alloc * m
    res = {}
    for acct in ACCOUNTS:
        if acct is None:
            r = per
        else:
            money = acct / 25
            units = np.round(alloc * money / unit_usd)
            ratio = (units * unit_usd / money) / alloc.where(alloc.abs() > 1e-12)
            r = per * ratio.fillna(0)
        day = r.dropna().groupby(level="day").mean()
        res["no rounding" if acct is None else f"{acct} USD"] = measures(day)
        if acct is not None:
            act = alloc.abs() > 1e-12
            res[f"{acct} USD"]["held_days_rounded_to_0"] = round(float((units[act] == 0).mean()), 3)
    out[name] = res
(HERE / "rounding.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out, indent=1))
