"""Iteration 14: robustness of rule 4's bar 0.5 and of the wider pool. (A) four splits, minimum-degree order; (B)
walk-forward, 21 paths, bar 0.5 against 0.6 on the same order; (C) walk-forward MD-W-0.5.

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter14_robust.py A|B|C

Why this cannot leak: every input is read on the estimation windows only (walk-forward: windows 1..k), the weights run
on the windows judged; the kind and step 5's answer on the common record are whole-record verdicts, alike for all.
"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter6_rules_both_ways as I6, iter7_pool as I7, iter8_four_splits as I8, iter12_min_degree as I12  # noqa: E402
import combine as cb  # noqa: E402

V = {"MD": (I6.PAY, ("paying",), 0.6), "MD-W": (I6.WIDE, ("paying", "confirmed"), 0.6), "MD-0.5": (I6.PAY, ("paying",), 0.5),
     "MD-W-0.5": (I6.WIDE, ("paying", "confirmed"), 0.5), "MD-0.7": (I6.PAY, ("paying",), 0.7)}
HERE = Path(__file__).resolve().parent


def split_task(arg):
    name, sname = arg; keys, kinds, bar = V[name]; cb.RELATED = bar; F.clear()
    WE, WJ = I7.SPLITS[sname]
    adm, boxes = I6.admitted(keys, WE, kinds); lo, _, _, _ = I12.degree_orders(adm, boxes, WE)
    w = I12.build(lo, boxes, WE); return name, sname, I7.on(F.portfolio(w), WJ), len(w)


def wf_bar_task(k):
    F.clear(); WE, WJ = frozenset(range(1, k + 1)), frozenset([k + 1])
    adm, boxes = I6.admitted(I6.PAY, WE, ("paying",))
    rng = np.random.default_rng(1000 + k)
    orders = [list(adm)] + [list(rng.permutation(adm)) for _ in range(20)]
    out = {}
    for bar in (0.5, 0.6):
        cb.RELATED = bar
        for i, o in enumerate(orders):
            c = I8.chosen_of(o, boxes, WE); out[(bar, i)] = I7.on(F.portfolio(cb.rule5({x: boxes[x] for x in c})[0]), WJ)
    return k, out


def wf_w05_task(k):
    cb.RELATED = 0.5; F.clear(); WE, WJ = frozenset(range(1, k + 1)), frozenset([k + 1])
    adm, boxes = I6.admitted(I6.WIDE, WE, ("paying", "confirmed")); lo, _, _, _ = I12.degree_orders(adm, boxes, WE)
    return k, I7.on(F.portfolio(I12.build(lo, boxes, WE)), WJ)


PARTS = {"9-32": frozenset(range(9, 33)), "9-18": frozenset(range(9, 19)), "19-32": frozenset(range(19, 33))}

if __name__ == "__main__":
    what = sys.argv[1]
    if what == "A":
        jobs = [(n, s) for s in I7.SPLITS for n in V]; S = {}; res = {}
        with ProcessPoolExecutor(3) as ex:
            for n, s, d, nb in ex.map(split_task, jobs):
                S[(n, s)] = (d, nb)
        for s, (WE, WJ) in I7.SPLITS.items():
            base = S[("MD", s)][0]; r = {}
            for n in V:
                d, nb = S[(n, s)]; r[n] = {"at20": I7.at20(d), "sharpe": round(cb.sharpe(d), 3), "books": nb}
                if n != "MD":
                    r[n]["won vs MD"] = "%d of %d" % I7.windows_won(base, d, WJ)
            res[s] = r; print(s, json.dumps(r), flush=True)
        (HERE / "iter14_A_splits.json").write_text(json.dumps(res, indent=1))
    if what == "B":
        S = {}
        with ProcessPoolExecutor(3) as ex:
            for k, out in ex.map(wf_bar_task, range(8, 32)):
                for key, s in out.items():
                    S.setdefault(key, []).append(s)
        S = {key: pd.concat(v).sort_index() for key, v in S.items()}; res = {}
        for p, Wp in PARTS.items():
            a5 = np.array([I7.at20(I7.on(S[(0.5, i)], Wp)) for i in range(21)]); a6 = np.array([I7.at20(I7.on(S[(0.6, i)], Wp)) for i in range(21)])
            won = [I7.windows_won(I7.on(S[(0.6, i)], Wp), I7.on(S[(0.5, i)], Wp), Wp) for i in range(21)]
            res[p] = {"paths where 0.5 is above 0.6": f"{int((a5 > a6).sum())} of 21", "mean difference": round(float((a5 - a6).mean()), 4),
                      "0.5 paths 10/50/90": [round(float(np.percentile(a5, q)), 4) for q in (10, 50, 90)],
                      "0.6 paths 10/50/90": [round(float(np.percentile(a6, q)), 4) for q in (10, 50, 90)],
                      "brief 0.5 / 0.6": [a5[0], a6[0]], "windows won by 0.5, pooled": f"{sum(a for a, _ in won)} of {sum(n for _, n in won)}"}
            print(p, json.dumps(res[p]), flush=True)
        (HERE / "iter14_B_bar_paths.json").write_text(json.dumps(res, indent=1, default=str))
    if what == "C":
        with ProcessPoolExecutor(3) as ex:
            d = pd.concat([s for _, s in ex.map(wf_w05_task, range(8, 32))]).sort_index()
        res = {p: {"at20": I7.at20(I7.on(d, Wp)), "sharpe": round(cb.sharpe(I7.on(d, Wp)), 3)} for p, Wp in PARTS.items()}
        print(json.dumps(res)); (HERE / "iter14_C_wf_w05.json").write_text(json.dumps(res, indent=1))
