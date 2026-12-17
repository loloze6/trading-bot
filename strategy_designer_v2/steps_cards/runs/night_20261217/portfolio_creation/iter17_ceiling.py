"""Iteration 17 (b, c): the pool's ceiling. How many independent bets do the admitted strategies hold (participation ratio
of the correlation matrix of their daily series), how many does the held set hold, and how much of the held
portfolio's out-of-sample return comes from its top 3 strategies (walk-forward: C1, the wider pool in minimum-degree order).

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter17_ceiling.py

Why this cannot leak: a description of records already measured; the walk-forward contributions use, at each window,
the weights read on the windows before it.
"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter6_rules_both_ways as I6, iter7_pool as I7, iter8_four_splits as I8, iter12_min_degree as I12  # noqa: E402
import combine as cb  # noqa: E402


def pr(X):
    C = X.corr().fillna(0).to_numpy(); np.fill_diagonal(C, 1); ev = np.clip(np.linalg.eigvalsh(C), 0, None)
    return round(float(ev.sum() ** 2 / (ev ** 2).sum()), 2)


def step(k):
    F.clear(); WE, WJ = frozenset(range(1, k + 1)), frozenset([k + 1])
    adm, boxes = I6.admitted(I6.WIDE, WE, ("paying", "confirmed")); lo, _, _, _ = I12.degree_orders(adm, boxes, WE)
    w = I12.build(lo, boxes, WE)
    contrib = {x: float(I7.on(I8.x(x), WJ).sum() * w[x]) for x in w}
    port = float(I7.on(F.portfolio(w), WJ).sum())
    return k, contrib, port


if __name__ == "__main__":
    res = {}
    for name, W in (("windows 1-31", frozenset(range(1, 32))), ("windows 1-18", F.W_FIRST)):
        F.clear()
        adm, boxes = I6.admitted(I6.WIDE, W, ("paying", "confirmed")); lo, _, dmax, dmean = I12.degree_orders(adm, boxes, W)
        held = I8.chosen_of(lo, boxes, W)
        admP, boxesP = I6.admitted(I6.PAY, W, ("paying",)); today = I8.chosen_of(admP, boxesP, W)
        XA = I7.on(pd.concat({x: I8.x(x) for x in adm}, axis=1).fillna(0.0), W)
        res[name] = {"admitted (wider pool)": len(adm), "independent bets in the admitted (participation ratio)": pr(XA),
                     "admitted paying only": len(admP), "independent bets in the paying admitted": pr(XA[admP]),
                     "C1 held": len(held), "independent bets in C1": pr(XA[held]),
                     "today's rules held": len(today), "independent bets in today's": pr(XA[today]),
                     "relations per strategy, mean / max": [round(dmean, 1), dmax]}
        print(name, res[name], flush=True)
    with ProcessPoolExecutor(3) as ex:
        steps = list(ex.map(step, range(8, 32)))
    tot = {}; port = 0.0
    for k, c, p in steps:
        port += p
        for x, v in c.items():
            tot[x] = tot.get(x, 0.0) + v
    s = pd.Series(tot).sort_values(ascending=False)
    res["walk-forward 9-32: contributions (sum of weighted daily returns)"] = {
        "portfolio sum": round(port, 4), "sum of the books' contributions": round(float(s.sum()), 4), "books ever held": len(s),
        "top 3": {F.short(k): round(v, 4) for k, v in s.head(3).items()}, "top 3 share of the sum": round(float(s.head(3).sum() / s.sum()), 3),
        "top 10 share": round(float(s.head(10).sum() / s.sum()), 3), "books with a negative contribution": int((s < 0).sum()),
        "bottom 3": {F.short(k): round(v, 4) for k, v in s.tail(3).items()}}
    print(json.dumps(res["walk-forward 9-32: contributions (sum of weighted daily returns)"], indent=1))
    (Path(__file__).resolve().parent / "iter17_ceiling.json").write_text(json.dumps(res, indent=1, default=str))
