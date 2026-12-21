"""Iteration 20: rule 4 stated as "the largest set of strategies no two of which are related" (the exact largest
independent set, mis.py), walk-forward and on the four splits, against C1 (minimum-degree order) and today's rules.

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter20_mis.py

Why this cannot leak: the relation graph is built on the estimation windows only (walk-forward: windows 1..k); the
weights run on the windows judged; the kind and step 5's answer on the common record are whole-record verdicts.
"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import binom
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter3_one_bet as I3, iter6_rules_both_ways as I6, iter7_pool as I7, iter12_min_degree as I12, mis as M  # noqa: E402
import combine as cb  # noqa: E402


def sets(WE):
    adm, boxes = I6.admitted(I6.WIDE, WE, ("paying", "confirmed"))
    D = I3.distance(adm, boxes, WE); R = D <= 1 - cb.RELATED + 1e-12; np.fill_diagonal(R, False)
    deg = R.sum(axis=1); st = np.where(R, 1 - D, 0).sum(axis=1)
    lo = [adm[i] for i in sorted(range(len(adm)), key=lambda i: (deg[i], st[i], adm[i]))]
    c1 = I12.build(lo, boxes, WE)
    idx, opt = M.largest_independent_set(R, st); held = [adm[i] for i in idx]
    mis = cb.rule5({x: boxes[x] for x in held})[0]
    admP, boxesP = I6.admitted(I6.PAY, WE, ("paying",)); T = I12.build(admP, boxesP, WE)
    return {"T": T, "C1": c1, "MIS": mis}, opt


def step(k):
    F.clear(); WE, WJ = frozenset(range(1, k + 1)), frozenset([k + 1]); W, opt = sets(WE)
    return k, {n: I7.on(F.portfolio(w), WJ) for n, w in W.items()}, {"opt": opt, "n": {n: len(w) for n, w in W.items()},
                                                                   "C1 and MIS share": len(set(W["C1"]) & set(W["MIS"]))}


def split(sname):
    F.clear(); WE, WJ = I7.SPLITS[sname]; W, opt = sets(WE)
    return sname, {n: I7.on(F.portfolio(w), WJ) for n, w in W.items()}, {"opt": opt, "n": {n: len(w) for n, w in W.items()}}


if __name__ == "__main__":
    S, info = {}, []
    with ProcessPoolExecutor(3) as ex:
        for k, ser, i in ex.map(step, range(8, 32)):
            info.append(i)
            for n, s in ser.items():
                S.setdefault(n, []).append(s)
        sp = list(ex.map(split, list(I7.SPLITS)))
    S = {n: pd.concat(v).sort_index() for n, v in S.items()}
    res = {"walk-forward steps solved to optimality": f"{sum(i['opt'] for i in info)} of {len(info)}",
           "held, mean": {n: round(float(np.mean([i['n'][n] for i in info])), 1) for n in ("T", "C1", "MIS")},
           "C1 and MIS strategies in common, mean": round(float(np.mean([i["C1 and MIS share"] for i in info])), 1)}
    for p, Wp in {"9-32": frozenset(range(9, 33)), "9-18": frozenset(range(9, 19)), "19-32": frozenset(range(19, 33))}.items():
        r = {}
        for n in ("T", "C1", "MIS"):
            d = I7.on(S[n], Wp); r[n] = {"at20": I7.at20(d), "sharpe": round(cb.sharpe(d), 3)}
            if n != "T":
                won, nw = I7.windows_won(I7.on(S["T"], Wp), d, Wp); r[n]["won vs T"] = f"{won} of {nw}"; r[n]["luck"] = round(float(binom.sf(won - 1, nw, 0.5)), 3)
        res["walk-forward " + p] = r
    for sname, ser, i in sp:
        WJ = I7.SPLITS[sname][1]; r = {"held": i["n"], "optimal": i["opt"]}
        for n in ("T", "C1", "MIS"):
            r[n] = I7.at20(ser[n])
            if n != "T":
                r[n + " won vs T"] = "%d of %d" % I7.windows_won(ser["T"], ser[n], WJ)
        res["split " + sname] = r
    print(json.dumps(res, indent=1, default=str)); (Path(__file__).resolve().parent / "iter20_mis.json").write_text(json.dumps(res, indent=1, default=str))
