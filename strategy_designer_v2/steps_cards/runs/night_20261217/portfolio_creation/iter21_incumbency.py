"""Iteration 21: C1 with incumbency (rule 4's pass takes first the strategies held at the previous step, in
minimum-degree order among themselves, then the others in minimum-degree order), walk-forward: churn and result.
Two starts: from C1's own set at the first step (C1-inc), and from today's set at the first step (migrate: today's
held strategies kept while admitted and unrelated, new bets added by the fewest relations).

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter21_incumbency.py

Why this cannot leak: at each step k every input is read on windows 1..k, the weights run on window k+1 only; the
previous step's held set was itself read on windows 1..k-1.
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import binom
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter6_rules_both_ways as I6, iter7_pool as I7, iter12_min_degree as I12  # noqa: E402
import combine as cb  # noqa: E402


def run(start):
    held, S, H = None, [], {}
    for k in range(8, 32):
        F.clear(); WE, WJ = frozenset(range(1, k + 1)), frozenset([k + 1])
        adm, boxes = I6.admitted(I6.WIDE, WE, ("paying", "confirmed")); lo, _, _, _ = I12.degree_orders(adm, boxes, WE)
        if held is None:
            if start == "today":
                admP, boxesP = I6.admitted(I6.PAY, WE, ("paying",)); held = list(I12.build(admP, boxesP, WE))
            else:
                held = list(I12.build(lo, boxes, WE))
        order = [x for x in lo if x in set(held)] + [x for x in lo if x not in set(held)]
        w = I12.build(order, boxes, WE); held = list(w); H[k] = w
        S.append(I7.on(F.portfolio(w), WJ)); print(start, k, len(w), flush=True)
    return pd.concat(S).sort_index(), H


def churn(H):
    kept = [len(set(H[k - 1]) & set(H[k])) / len(H[k - 1]) for k in range(9, 32)]
    moved = [0.5 * sum(abs(H[k - 1].get(x, 0) / sum(H[k - 1].values()) - H[k].get(x, 0) / sum(H[k].values())) for x in set(H[k - 1]) | set(H[k])) for k in range(9, 32)]
    return {"kept per step, mean / lowest": [round(float(np.mean(kept)), 3), round(float(min(kept)), 3)],
            "money moved per step, mean / highest": [round(float(np.mean(moved)), 3), round(float(max(moved)), 3)],
            "ever held": len({x for k in H for x in H[k]}), "held, mean": round(float(np.mean([len(H[k]) for k in H])), 1)}


if __name__ == "__main__":
    res = {}
    T = []
    for k in range(8, 32):
        F.clear(); WE, WJ = frozenset(range(1, k + 1)), frozenset([k + 1])
        admP, boxesP = I6.admitted(I6.PAY, WE, ("paying",)); T.append(I7.on(F.portfolio(I12.build(admP, boxesP, WE)), WJ))
    T = pd.concat(T).sort_index()
    for start in ("C1", "today"):
        d, H = run(start); r = {"churn": churn(H)}
        for p, Wp in {"9-32": frozenset(range(9, 33)), "9-18": frozenset(range(9, 19)), "19-32": frozenset(range(19, 33))}.items():
            won, nw = I7.windows_won(I7.on(T, Wp), I7.on(d, Wp), Wp)
            r[p] = {"today": I7.at20(I7.on(T, Wp)), "with incumbency": I7.at20(I7.on(d, Wp)), "won vs today": f"{won} of {nw}",
                    "luck": round(float(binom.sf(won - 1, nw, 0.5)), 3), "sharpe": round(cb.sharpe(I7.on(d, Wp)), 3)}
        res["start from " + start] = r; print(json.dumps(r), flush=True)
    (Path(__file__).resolve().parent / "iter21_incumbency.json").write_text(json.dumps(res, indent=1))
