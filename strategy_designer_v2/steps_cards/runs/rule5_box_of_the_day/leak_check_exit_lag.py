"""Leak check, part 2 (RULE5_BOX_OF_THE_DAY_RUN.md): for v8 books whose idea names a regime, the held coin-days outside it in the record's columns, and whether each such streak follows a held day inside it (an exit lag) or not (a position ahead of the regime). VENV_PYTHON runs/rule5_box_of_the_day/leak_check_exit_lag.py
Ran on commit 069bc3188bc (branch rule5-box-of-the-day), which held the option `combine.RULE5_BOX_OF_THE_DAY`; the option
was removed after the operator's decision (2026-12-03), so this script runs only from a checkout of that commit.
"""
import json, sys
from pathlib import Path
import pandas as pd
STEPS = Path("/home/user/trading-bot/strategy_designer_v2/steps_cards")
for p in ("orchestration/combine/helper", "orchestration/portfolio_analysis/helper", "common"):
    sys.path.insert(0, str(STEPS / p))
import update as up, combine as cb, analyse_portfolio as A, boxes as bx
rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
v8 = json.loads((STEPS / "orchestration/combine/portfolios/v8/portfolio.json").read_text())
for b in v8["books"]:
    k = b["key"]; reg = A.TB_book_regime(rows[k])
    if not reg: continue
    rec = STEPS / "04_backtest" / rows[k]["run"] / "common" / "backtests" / rows[k]["id"]
    d = bx.coin_days(rec); d["regime"] = bx.day_regimes(d, rec, bx.DATA)
    d = d.sort_values(["coin", "window", "day"])
    d["prev_regime"] = d.groupby(["coin", "window"]).regime.shift(1)
    ins = lambda x: isinstance(x, str) and all(e in x.split() for e in reg.split())
    h = d[d.position.abs() > 1e-9]
    out_t = h[~h.regime.map(ins)]
    print(k[:60], "| regime", reg, "| bar", rows[k]["id"][-3:], "| held", len(h), "| outside at t", len(out_t),
          "| of which inside at t-1", int(out_t.prev_regime.map(ins).sum()),
          "| outside at t-1 overall", int((~h.prev_regime.map(ins)).sum()))
    print("  outside-at-t regimes:", out_t.regime.value_counts().head(4).to_dict())
k = [b["key"] for b in v8["books"] if "067-02" in b["key"]][0]
rec = STEPS / "04_backtest" / rows[k]["run"] / "common" / "backtests" / rows[k]["id"]
d = bx.coin_days(rec); d["regime"] = bx.day_regimes(d, rec, bx.DATA)
h = d[d.position.abs() > 1e-9]
o = h[~h.regime.map(lambda x: isinstance(x, str) and x == "choppy calm")]
print(o.groupby("coin").size().sort_values().tail(8).to_dict())
print(o.groupby(o.day.dt.year).size().to_dict())
print("has columns in chart:", [c for c in d.columns if c.startswith("regime_")])
# run lengths of outside streaks
o = o.sort_values(["coin","day"]); g = (o.day.diff().dt.days.ne(1) | o.coin.ne(o.coin.shift())).cumsum()
print("streak lengths:", o.groupby(g).size().value_counts().sort_index().to_dict())
d = d.sort_values(["coin", "window", "day"]).copy()
d["held"] = d.position.abs() > 1e-9; d["ins"] = d.regime.map(lambda x: x == "choppy calm")
first = o.groupby(g).head(1)
prev = d.set_index(["coin", "day"])
pk = pd.MultiIndex.from_arrays([first.coin, first.day - pd.Timedelta(days=1)])
p = prev[~prev.index.duplicated()].reindex(pk)
print("streaks:", len(first), "| previous day held inside the regime:", int((p.held & p.ins).sum()),
      "| previous day held outside:", int((p.held & ~p.ins.astype(bool)).sum()), "| previous day not held:", int((~p.held.astype(bool)).sum()))
print(first.assign(prev_held=p.held.to_numpy(), prev_in=p.ins.to_numpy())[lambda x: ~(x.prev_held.astype(bool) & x.prev_in.astype(bool))][["coin","day","regime","position"]].head(10).to_string())
