"""Iteration 19: the control of C1 on its own pool: rule 4 in maximum-degree order (the most connected first) on the
wider pool, walk-forward, against today's rules and C1.

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter19_control.py

Why this cannot leak: at each step k every input is read on windows 1..k, the weights run on window k+1 only.
"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter6_rules_both_ways as I6, iter7_pool as I7, iter12_min_degree as I12  # noqa: E402
import combine as cb  # noqa: E402


def step(k):
    F.clear(); WE, WJ = frozenset(range(1, k + 1)), frozenset([k + 1])
    adm, boxes = I6.admitted(I6.WIDE, WE, ("paying", "confirmed")); lo, hi, _, _ = I12.degree_orders(adm, boxes, WE)
    wl, wh = I12.build(lo, boxes, WE), I12.build(hi, boxes, WE)
    return k, {"C1 (min-degree)": I7.on(F.portfolio(wl), WJ), "max-degree, wider pool": I7.on(F.portfolio(wh), WJ)}, (len(wl), len(wh))


if __name__ == "__main__":
    S, n = {}, []
    with ProcessPoolExecutor(3) as ex:
        for k, ser, nb in ex.map(step, range(8, 32)):
            n.append(nb)
            for key, s in ser.items():
                S.setdefault(key, []).append(s)
    S = {key: pd.concat(v).sort_index() for key, v in S.items()}
    res = {"books mean (min, max)": [float(np.mean([a for a, _ in n])), float(np.mean([b for _, b in n]))]}
    for p, Wp in {"9-32": frozenset(range(9, 33)), "9-18": frozenset(range(9, 19)), "19-32": frozenset(range(19, 33))}.items():
        res[p] = {key: {"at20": I7.at20(I7.on(s, Wp)), "sharpe": round(cb.sharpe(I7.on(s, Wp)), 3)} for key, s in S.items()}
    print(json.dumps(res, indent=1)); (Path(__file__).resolve().parent / "iter19_control.json").write_text(json.dumps(res, indent=1))
