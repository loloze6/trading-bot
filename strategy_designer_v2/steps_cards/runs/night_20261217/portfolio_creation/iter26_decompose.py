"""Iteration 26: C2's gain decomposed: rule 4 as the largest independent set on the paying pool alone (no A2 books),
walk-forward, beside today's rules and C2.

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter26_decompose.py

Why this cannot leak: at each step k every input is read on windows 1..k, the weights run on window k+1 only.
"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import binom
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter3_one_bet as I3, iter6_rules_both_ways as I6, iter7_pool as I7, mis as M  # noqa: E402
import combine as cb  # noqa: E402


def step(k):
    F.clear(); WE, WJ = frozenset(range(1, k + 1)), frozenset([k + 1])
    adm, boxes = I6.admitted(I6.PAY, WE, ("paying",))
    D = I3.distance(adm, boxes, WE); R = D <= 1 - cb.RELATED + 1e-12; np.fill_diagonal(R, False); st = np.where(R, 1 - D, 0).sum(axis=1)
    held = [adm[i] for i in M.largest_independent_set(R, st)[0]]
    return k, I7.on(F.portfolio(cb.rule5({x: boxes[x] for x in held})[0]), WJ), len(held)


if __name__ == "__main__":
    S, n = [], []
    with ProcessPoolExecutor(2) as ex:
        for k, s, nb in ex.map(step, range(8, 32)):
            S.append(s); n.append(nb)
    S = pd.concat(S).sort_index(); ref = json.loads((Path(__file__).resolve().parent / "iter20_mis.json").read_text())
    res = {"held mean": float(np.mean(n))}
    for p, Wp in {"9-32": frozenset(range(9, 33)), "9-18": frozenset(range(9, 19)), "19-32": frozenset(range(19, 33))}.items():
        res[p] = {"largest independent set, paying pool": I7.at20(I7.on(S, Wp)), "sharpe": round(cb.sharpe(I7.on(S, Wp)), 3),
                  "C2 (with A2's books)": ref["walk-forward " + p]["MIS"]["at20"], "today": ref["walk-forward " + p]["T"]["at20"]}
    print(json.dumps(res, indent=1)); (Path(__file__).resolve().parent / "iter26_decompose.json").write_text(json.dumps(res, indent=1))
