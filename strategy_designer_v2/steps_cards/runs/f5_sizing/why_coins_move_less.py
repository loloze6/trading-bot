"""F8, the operator's question (2026-12-07): why does a coin move less than its target? Per coin-day of v8's common
records (daily, the position held at the previous close):
- how many strategies hold a position at once, and their weights summed (activity x weight);
- offsetting: |sum of weight x position| / sum of weight x |position| (1 = no strategy cancels another);
- diversification: the coin's volatility / the sum of its strategies' weighted volatilities (1 = they move together).
Writes why_coins_move_less.json here.

  VENV_PYTHON why_coins_move_less.py
"""
import json, sys
from pathlib import Path
import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
sys.path.insert(0, str(STEPS / "orchestration/combine/helper"))
import combine as cb
v8 = json.loads((STEPS / "orchestration/combine/portfolios/v8/portfolio.json").read_text())
rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
R, P, W = {}, {}, {}
for b in v8["books"]:
    cr = cb.coin_returns(rows[b["key"]], "common")
    cr = cr[~cr.index.duplicated()]
    R[b["key"]] = cr.ret
    P[b["key"]] = cr.groupby(level="coin").position.shift(1)
    W[b["key"]] = b["weight"]
R, P = pd.DataFrame(R), pd.DataFrame(P).reindex(columns=list(W))
w = pd.Series(W)
P = P.reindex(R.index)
held = P.abs() > 1e-9
active = held.any(axis=1)
n_at_once = held.sum(axis=1)[active]
weight_in_use = (held * w).sum(axis=1)[active]
gross = (P.abs() * w).sum(axis=1)[active]
net = (P * w).sum(axis=1).abs()[active]
coin_ret = (R * w).sum(axis=1, min_count=1)
div = {}
for c, g in R.groupby(level="coin"):
    wv = (g.std() * w).sum()
    div[c] = coin_ret.loc[g.index].std() / wv if wv > 0 else None
div = pd.Series(div).dropna()
out = {"strategies_holding_at_once_median": float(n_at_once.median()), "strategies_holding_at_once_mean": round(n_at_once.mean(), 2),
       "weight_in_use_when_active_mean": round(weight_in_use.mean(), 3),
       "offset_net_over_gross_mean": round((net / gross).mean(), 3),
       "diversification_coin_vol_over_sum_of_parts_median": round(div.median(), 3),
       "mean_abs_position_when_held": round(P.abs()[held].stack().mean(), 3)}
(HERE / "why_coins_move_less.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out, indent=1))
