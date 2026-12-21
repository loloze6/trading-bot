"""Iteration 13: walk-forward of the rule set with rule 4 in minimum-degree order, and its parts changed one at a time:
the wider pool, no box exclusion, rule 4's bar 0.5 and 0.7.

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter13_wf_parts.py

Why this cannot leak: at each step k every input is read on windows 1..k and the weights run on window k+1 only; the
kind and step 5's answer on the common record are whole-record verdicts, alike for all.
"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter6_rules_both_ways as I6, iter7_pool as I7, iter12_min_degree as I12  # noqa: E402
import combine as cb  # noqa: E402

VARIANTS = {"MD": (I6.PAY, ("paying",), True, 0.6), "MD-W": (I6.WIDE, ("paying", "confirmed"), True, 0.6),
            "MD-NB": (I6.PAY, ("paying",), False, 0.6), "MD-0.5": (I6.PAY, ("paying",), True, 0.5),
            "MD-0.7": (I6.PAY, ("paying",), True, 0.7)}


def task(arg):
    name, k = arg; keys, kinds, excl, bar = VARIANTS[name]; cb.RELATED = bar; F.clear()
    WE, WJ = frozenset(range(1, k + 1)), frozenset([k + 1])
    adm, boxes = I6.admitted(keys, WE, kinds, excl)
    lo, _, _, _ = I12.degree_orders(adm, boxes, WE)
    w = I12.build(lo, boxes, WE)
    return name, k, I7.on(F.portfolio(w), WJ), len(w), len(adm)


if __name__ == "__main__":
    jobs = [(n, k) for n in VARIANTS for k in range(8, 32)]
    S, B = {}, {}
    with ProcessPoolExecutor(3) as ex:
        for name, k, s, nb, na in ex.map(task, jobs):
            S.setdefault(name, []).append(s); B.setdefault(name, []).append((nb, na))
    S = {n: pd.concat(v).sort_index() for n, v in S.items()}
    res = {}
    for p, Wp in {"9-32": frozenset(range(9, 33)), "9-18": frozenset(range(9, 19)), "19-32": frozenset(range(19, 33))}.items():
        r = {}
        for n in VARIANTS:
            d = I7.on(S[n], Wp); r[n] = {"at20": I7.at20(d), "sharpe": round(cb.sharpe(d), 3), "worst fall unscaled": round(F.up.worst_fall(d), 4)}
            if n != "MD":
                r[n]["won vs MD"] = "%d of %d" % I7.windows_won(I7.on(S["MD"], Wp), d, Wp)
        res[p] = r; print(p, json.dumps(r), flush=True)
    res["books held / admitted, mean"] = {n: [round(float(np.mean([a for a, _ in v])), 1), round(float(np.mean([b for _, b in v])), 1)] for n, v in B.items()}
    print(res["books held / admitted, mean"])
    (Path(__file__).resolve().parent / "iter13_wf_parts.json").write_text(json.dumps(res, indent=1, default=str))
