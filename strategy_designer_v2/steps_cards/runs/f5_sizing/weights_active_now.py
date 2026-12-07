"""F8, the operator's variant (2026-12-07, "Go, measure it once at equal risk"): on each coin-day, the coin's money is
shared by the strategies holding a position at the previous close: (a) equally, 1 / the number holding; (b) in
proportion to their rule 5 weights (each weight / the sum of the holders' weights). Against rule 5's fixed weights,
all at the same 20 % a year. No lookahead: the share uses the positions held at the previous close, which earn the day's
return. Also: the share of coin-days with a single holder, the median coin position when held (the rounding problem),
the result year by year. Writes weights_active_now.json here.

  VENV_PYTHON weights_active_now.py
"""
import json, math, sys
from pathlib import Path
import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
sys.path.insert(0, str(STEPS / "orchestration/combine/helper"))
import combine as cb
TARGET = 0.20 / math.sqrt(365)
v8 = json.loads((STEPS / "orchestration/combine/portfolios/v8/portfolio.json").read_text())
rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
R, P, W = {}, {}, {}
for b in v8["books"]:
    cr = cb.coin_returns(rows[b["key"]], "common")
    cr = cr[~cr.index.duplicated()]
    R[b["key"]], W[b["key"]] = cr.ret, b["weight"]
    P[b["key"]] = cr.groupby(level="coin").position.shift(1)
R = pd.DataFrame(R); P = pd.DataFrame(P).reindex(index=R.index, columns=R.columns).fillna(0); w = pd.Series(W)[R.columns]
held = P.abs() > 1e-9
n = held.sum(axis=1)
fixed = pd.DataFrame(1, index=R.index, columns=R.columns).mul(w, axis=1)
equal = held.div(n.where(n > 0), axis=0).fillna(0)
prop = held.mul(w, axis=1)
prop = prop.div(prop.sum(axis=1).where(n > 0), axis=0).fillna(0)


def run(weights):
    per = (R * weights).sum(axis=1, min_count=1).dropna()
    day = per.groupby(level="day").mean()
    k = TARGET / day.std()
    d = day * k
    eq = (1 + d).cumprod()
    pos = (P * weights).sum(axis=1).abs() * k
    years = d.groupby(d.index.year).apply(lambda x: round(x.mean() / x.std() * math.sqrt(365), 2) if x.std() > 0 else None)
    return {"multiplier_to_20pct": round(k, 3), "sharpe": round(d.mean() / d.std() * math.sqrt(365), 3),
            "yearly_mean": round(d.mean() * 365, 4), "worst_fall": round(float((1 - eq / eq.cummax()).max()), 4),
            "median_coin_position_when_held": round(pos[n > 0].median(), 4),
            "share_of_held_coin_days_below_a_tenth_of_the_median_fixed": None,
            "sharpe_by_year": {int(y): v for y, v in years.items()}}, pos


out = {"single_holder_share_of_held_coin_days": round((n[n > 0] == 1).mean(), 3)}
res = {}
for name, wts in (("rule 5 fixed weights", fixed), ("1 / number holding", equal), ("rule 5 weights shared among holders", prop)):
    out[name], res[name] = run(wts)
ref = res["rule 5 fixed weights"][n > 0].median()
for name in res:
    out[name]["share_of_held_coin_days_below_a_tenth_of_the_median_fixed"] = round((res[name][n > 0] < ref / 10).mean(), 3)
(HERE / "weights_active_now.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out, indent=1))
