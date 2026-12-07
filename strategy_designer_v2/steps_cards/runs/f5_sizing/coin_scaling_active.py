"""F8, the operator's question (2026-12-07): the coin factor measured on active days only (days the coin's strategies
hold a position), so flat days are not compensated; only the offsetting of the strategies on a coin while they act.
Per coin: share of active days, daily volatility on active days, the factor = target / that volatility. Then the
portfolio over all days: with the coin factors only, and the correlation factor (mean coin volatility / portfolio
volatility, all days, after the coin factors). Writes coin_scaling_active.json here.

  VENV_PYTHON coin_scaling_active.py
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
rets, poss = [], []
for b in v8["books"]:
    cr = cb.coin_returns(rows[b["key"]], "common")
    cr = cr[~cr.index.duplicated()]
    rets.append(cr.ret * b["weight"])
    poss.append(cr.groupby(level="coin").position.shift(1).abs())      # the position held at the previous close
ret = pd.concat(rets, axis=1).sum(axis=1, min_count=1).dropna()
held = pd.concat(poss, axis=1).fillna(0).sum(axis=1).reindex(ret.index).fillna(0)
active = held > 1e-9


def measures(day):
    eq = (1 + day).cumprod()
    return {"sharpe": round(day.mean() / day.std() * math.sqrt(365), 3), "annual_vol": round(day.std() * math.sqrt(365), 4),
            "worst_fall": round(float((1 - eq / eq.cummax()).max()), 4)}


per = {}
for c, r in ret.groupby(level="coin"):
    a = active.loc[r.index]
    per[c] = {"active_share": round(a.mean(), 3), "vol_all": r.std(), "vol_active": r[a].std()}
sc = pd.Series({c: TARGET / v["vol_active"] for c, v in per.items()})
scaled = ret * sc.reindex(ret.index.get_level_values("coin")).to_numpy()
day = scaled.groupby(level="day").mean()
corr = scaled.groupby(level="coin").std().mean() / day.std()
out = {"active_share_median": round(pd.Series({c: v["active_share"] for c, v in per.items()}).median(), 3),
       "coin_vol_active_median": round(pd.Series({c: v["vol_active"] for c, v in per.items()}).median(), 5),
       "coin_factor_active": [round(sc.min(), 2), round(sc.median(), 2), round(sc.max(), 2)],
       "coin_factor_active_by_coin": {c: round(v, 3) for c, v in sc.items()},
       "portfolio_with_coin_factors": measures(day), "correlation_factor": round(corr, 3),
       "portfolio_with_both": measures(day * corr)}
(HERE / "coin_scaling_active.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out, indent=1))
