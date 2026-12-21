"""Iteration 12: rule 4's greedy pass in minimum-degree order (order-free), against rule 4's random orders; walk-forward
and four splits.

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter12_min_degree.py

Why this cannot leak: every input (boxes, box t, correlations, the degrees) is read on the estimation windows only;
the weights run on the windows judged; the kind and step 5's answer on the common record are whole-record verdicts.
"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter3_one_bet as I3  # noqa: E402
import iter6_rules_both_ways as I6, iter7_pool as I7, iter8_four_splits as I8  # noqa: E402
import combine as cb  # noqa: E402

N_WF, N_SPLIT = 21, 101


def degree_orders(adm, boxes, WE):
    D = I3.distance(adm, boxes, WE); R = D <= 1 - cb.RELATED + 1e-12; np.fill_diagonal(R, False)
    deg = R.sum(axis=1); strength = np.where(R, 1 - D, 0).sum(axis=1)
    lo = [adm[i] for i in sorted(range(len(adm)), key=lambda i: (deg[i], strength[i], adm[i]))]
    hi = [adm[i] for i in sorted(range(len(adm)), key=lambda i: (-deg[i], -strength[i], adm[i]))]
    return lo, hi, int(deg.max()), float(deg.mean())


def build(order, boxes, WE):
    c = I8.chosen_of(order, boxes, WE); return cb.rule5({x: boxes[x] for x in c})[0]


def wf_step(k):
    WE, WJ = frozenset(range(1, k + 1)), frozenset([k + 1])
    adm, boxes = I6.admitted(I6.PAY, WE, ("paying",))
    lo, hi, dmax, dmean = degree_orders(adm, boxes, WE)
    rng = np.random.default_rng(1000 + k)
    orders = {"min-degree": lo, "max-degree": hi, 0: adm, **{i: list(rng.permutation(adm)) for i in range(1, N_WF)}}
    out = {}
    for n, o in orders.items():
        w = build(o, boxes, WE); out[n] = I7.on(F.portfolio(w), WJ); out[(n, "books")] = len(w)
    return k, out


if __name__ == "__main__":
    res = {"walk-forward": {}, "splits": {}}
    with ProcessPoolExecutor(4) as ex:
        steps = list(ex.map(wf_step, range(8, 32)))
    S = {}
    books = {}
    for k, out in steps:
        for n, s in out.items():
            if isinstance(n, tuple):
                books.setdefault(n[0], []).append(s)
            else:
                S.setdefault(n, []).append(s)
    S = {n: pd.concat(v).sort_index() for n, v in S.items()}
    for p, Wp in {"9-32": frozenset(range(9, 33)), "9-18": frozenset(range(9, 19)), "19-32": frozenset(range(19, 33))}.items():
        R = np.array([I7.at20(I7.on(S[i], Wp)) for i in range(N_WF)])
        r = {"rule 4 paths 10/50/90": [round(float(np.percentile(R, q)), 4) for q in (10, 50, 90)], "brief": R[0]}
        for n in ("min-degree", "max-degree"):
            v = I7.at20(I7.on(S[n], Wp))
            r[n] = {"at20": v, "percentile": round(float((R < v).mean()), 2), "sharpe": round(cb.sharpe(I7.on(S[n], Wp)), 3),
                    "mean books": round(float(np.mean(books[n])), 1)}
        r["rule 4 paths mean books"] = round(float(np.mean([np.mean(books[i]) for i in range(N_WF)])), 1)
        res["walk-forward"][p] = r; print("walk-forward", p, json.dumps(r, default=str), flush=True)
    for sname, (WE, WJ) in I7.SPLITS.items():
        adm, boxes = I6.admitted(I6.PAY, WE, ("paying",)); lo, hi, dmax, dmean = degree_orders(adm, boxes, WE)
        rng = np.random.default_rng(20261217)
        Rv = [I7.at20(I7.on(F.portfolio(build(o, boxes, WE)), WJ)) for o in [list(adm)] + [list(rng.permutation(adm)) for _ in range(N_SPLIT - 1)]]
        Rv = np.array(Rv); r = {"rule 4 orders 10/50/90": [round(float(np.percentile(Rv[1:], q)), 4) for q in (10, 50, 90)], "degree max/mean": [dmax, round(dmean, 2)]}
        for n, o in (("min-degree", lo), ("max-degree", hi)):
            w = build(o, boxes, WE); v = I7.at20(I7.on(F.portfolio(w), WJ))
            r[n] = {"at20": v, "percentile": round(float((Rv[1:] < v).mean()), 2), "books": len(w)}
        res["splits"][sname] = r; print(sname, json.dumps(r, default=str), flush=True)
    (Path(__file__).resolve().parent / "iter12_min_degree.json").write_text(json.dumps(res, indent=1, default=str))
