"""F8, the weight rule (the operator, 2026-12-07: "measure the weight rule fix first"). Rule 5 today: a strategy's weight
= 1 / the number of strategies in its most crowded box, the same in every box it is placed in, so most boxes use less than
their money. Measured here: per box, the strategies placed in it share all of it (1 / n of that box); a strategy holding a
position in a box it is not placed in keeps its rule 5 weight. On v8's common records, against today's weights, at the
raw scale and at the same 20 % a year; then the coins' daily volatility (what the coin factor would still compensate).

The box of a day's return is the coin's regime at the previous day's close and the side of the position held then (a
return is earned by the position held at the previous close: no later information). Writes weights_per_box.json here.

  VENV_PYTHON weights_per_box.py
"""
import collections, json, math, sys
from pathlib import Path
import numpy as np, pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
sys.path.insert(0, str(STEPS / "orchestration/combine/helper"))
import boxes as bx, update as up, combine as cb
TARGET = 0.20 / math.sqrt(365)
v8 = json.loads((STEPS / "orchestration/combine/portfolios/v8/portfolio.json").read_text())
rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
crowd = collections.Counter(x for b in v8["books"] for x in b["boxes"])
parts_old, parts_new, use_old, use_new = [], [], [], []
for b in v8["books"]:
    rec = up.record_dir(rows[b["key"]])
    d = bx.coin_days(rec)
    d["regime"] = bx.day_regimes(d, rec, bx.DATA)
    g = d.groupby(["coin", "window"])
    d["ret"] = g.value.pct_change()
    held_pos, held_reg = g.position.shift(1), g.regime.shift(1)
    side = np.where(held_pos > 1e-9, "long", np.where(held_pos < -1e-9, "short", None))
    box = [f"{r} {s}" if isinstance(r, str) and s is not None else None for r, s in zip(held_reg, side)]
    w_new = [1 / crowd[x] if x in b["boxes"] else b["weight"] for x in box]
    idx = pd.MultiIndex.from_arrays([d.day, d.coin], names=["day", "coin"])
    r = d.ret.to_numpy()
    parts_old.append(pd.Series(r * b["weight"], index=idx)); parts_new.append(pd.Series(r * np.array(w_new), index=idx))
    pos = d.position.abs().to_numpy()
    w_new_now = [1 / crowd[f"{rg} {'long' if p > 0 else 'short'}"] if isinstance(rg, str) and abs(p) > 1e-9
                 and f"{rg} {'long' if p > 0 else 'short'}" in b["boxes"] else b["weight"] for rg, p in zip(d.regime, d.position)]
    use_old.append(pd.Series(pos * b["weight"], index=idx)); use_new.append(pd.Series(pos * np.array(w_new_now), index=idx))


def combine(parts):
    s = pd.concat(parts, axis=1)
    per = s.sum(axis=1, min_count=1).dropna()
    return per, per.groupby(level="day").mean()


def measures(day):
    eq = (1 + day).cumprod()
    return {"sharpe": round(day.mean() / day.std() * math.sqrt(365), 3), "annual_vol": round(day.std() * math.sqrt(365), 4),
            "yearly_mean": round(day.mean() * 365, 4), "worst_fall": round(float((1 - eq / eq.cummax()).max()), 4)}


out = {}
for name, parts, use in (("today's weights", parts_old, use_old), ("weights per box", parts_new, use_new)):
    per, day = combine(parts)
    n = per.index.get_level_values("coin").nunique()
    money = pd.concat(use, axis=1).sum(axis=1).groupby(level="day").sum() / n
    k = TARGET / day.std()
    out[name] = {"raw": measures(day), "money_in_use_mean": round(money.mean(), 4), "money_in_use_max": round(money.max(), 3),
                 "coin_daily_vol_median": round(per.groupby(level="coin").std().median(), 5),
                 "multiplier_to_20pct": round(k, 3), "at_20pct": measures(day * k)}
(HERE / "weights_per_box.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out, indent=1))
