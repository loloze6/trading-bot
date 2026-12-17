"""Iteration 25: C2 with "related" read as a plain correlation of the two daily series over all days (no box), against
C2 (rule 4's measure on the days of the shared boxes) and today's rules, walk-forward.

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter25_plain_corr.py

Why this cannot leak: at each step k every input is read on windows 1..k, the weights run on window k+1 only.
"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import binom
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter6_rules_both_ways as I6, iter7_pool as I7, iter8_four_splits as I8, mis as M  # noqa: E402
import combine as cb  # noqa: E402


def step(k):
    F.clear(); WE, WJ = frozenset(range(1, k + 1)), frozenset([k + 1])
    adm, boxes = I6.admitted(I6.WIDE, WE, ("paying", "confirmed"))
    X = I7.on(pd.concat({x: I8.x(x) for x in adm}, axis=1).fillna(0.0), WE)
    C = X.corr().abs().fillna(0).to_numpy(); np.fill_diagonal(C, 0)
    R = C >= cb.RELATED; st = np.where(R, C, 0).sum(axis=1)
    held = [adm[i] for i in M.largest_independent_set(R, st)[0]]
    return k, I7.on(F.portfolio(cb.rule5({x: boxes[x] for x in held})[0]), WJ), len(held), float(R.sum(axis=1).mean())


if __name__ == "__main__":
    S, n, deg = [], [], []
    with ProcessPoolExecutor(2) as ex:
        for k, s, nb, dg in ex.map(step, range(8, 32)):
            S.append(s); n.append(nb); deg.append(dg)
    S = pd.concat(S).sort_index(); res = {"held mean": float(np.mean(n)), "relations per strategy, mean": float(np.mean(deg))}
    ref = json.loads((Path(__file__).resolve().parent / "iter20_mis.json").read_text())
    for p, Wp in {"9-32": frozenset(range(9, 33)), "9-18": frozenset(range(9, 19)), "19-32": frozenset(range(19, 33))}.items():
        d = I7.on(S, Wp)
        res[p] = {"C2, plain correlation": I7.at20(d), "sharpe": round(cb.sharpe(d), 3),
                  "C2, rule 4's measure (iteration 20)": ref["walk-forward " + p]["MIS"]["at20"], "today": ref["walk-forward " + p]["T"]["at20"]}
    print(json.dumps(res, indent=1)); (Path(__file__).resolve().parent / "iter25_plain_corr.json").write_text(json.dumps(res, indent=1))
