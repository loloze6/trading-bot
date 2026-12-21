"""Iteration 15: the candidate C1 (wider pool, rule 4 in minimum-degree order, rule 5) against today's rules exactly
(T: paying pool, brief order), walk-forward; and the wider pool against the paying pool under rule 4's random orders.

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter15_candidate.py

Why this cannot leak: at each step k every input is read on windows 1..k and the weights run on window k+1 only; the
kind and step 5's answer on the common record are whole-record verdicts (C1 reads one fewer: no step 6).
"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import binom
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter6_rules_both_ways as I6, iter7_pool as I7, iter8_four_splits as I8, iter12_min_degree as I12  # noqa: E402
import combine as cb  # noqa: E402

N = 21


def step(k):
    F.clear(); WE, WJ = frozenset(range(1, k + 1)), frozenset([k + 1]); out = {}
    for pool, keys, kinds in (("P", I6.PAY, ("paying",)), ("W", I6.WIDE, ("paying", "confirmed"))):
        adm, boxes = I6.admitted(keys, WE, kinds)
        rng = np.random.default_rng(1000 + k)
        orders = [list(adm)] + [list(rng.permutation(adm)) for _ in range(N - 1)]
        for i, o in enumerate(orders):
            c = I8.chosen_of(o, boxes, WE); out[(pool, i)] = I7.on(F.portfolio(cb.rule5({x: boxes[x] for x in c})[0]), WJ)
        if pool == "W":
            lo, _, _, _ = I12.degree_orders(adm, boxes, WE); w = I12.build(lo, boxes, WE)
            out[("C1", 0)] = I7.on(F.portfolio(w), WJ); out[("C1 books", 0)] = len(w)
    return k, out


if __name__ == "__main__":
    S = {}; books = []
    with ProcessPoolExecutor(3) as ex:
        for k, out in ex.map(step, range(8, 32)):
            print(k, flush=True)
            for key, s in out.items():
                if key[0] == "C1 books":
                    books.append(s)
                else:
                    S.setdefault(key, []).append(s)
    S = {key: pd.concat(v).sort_index() for key, v in S.items()}; res = {"C1 books mean": float(np.mean(books))}
    for p, Wp in {"9-32": frozenset(range(9, 33)), "9-18": frozenset(range(9, 19)), "19-32": frozenset(range(19, 33))}.items():
        aP = np.array([I7.at20(I7.on(S[("P", i)], Wp)) for i in range(N)]); aW = np.array([I7.at20(I7.on(S[("W", i)], Wp)) for i in range(N)])
        c1 = I7.at20(I7.on(S[("C1", 0)], Wp)); won, n = I7.windows_won(I7.on(S[("P", 0)], Wp), I7.on(S[("C1", 0)], Wp), Wp)
        wonW = [I7.windows_won(I7.on(S[("P", i)], Wp), I7.on(S[("W", i)], Wp), Wp) for i in range(N)]
        res[p] = {"P paths (today's pool, rule 4's orders) 10/50/90": [round(float(np.percentile(aP, q)), 4) for q in (10, 50, 90)],
                  "W paths (wider pool, rule 4's orders) 10/50/90": [round(float(np.percentile(aW, q)), 4) for q in (10, 50, 90)],
                  "paths where W is above P (same index)": f"{int((aW > aP).sum())} of {N}", "W windows won vs P, pooled": f"{sum(a for a, _ in wonW)} of {sum(b for _, b in wonW)}",
                  "T today (brief)": aP[0], "C1": c1, "C1 percentile among P paths": round(float((aP < c1).mean()), 2),
                  "C1 windows won vs T": f"{won} of {n}", "luck": round(float(binom.sf(won - 1, n, 0.5)), 3),
                  "Sharpe T / C1": [round(cb.sharpe(I7.on(S[("P", 0)], Wp)), 3), round(cb.sharpe(I7.on(S[("C1", 0)], Wp)), 3)],
                  "worst fall unscaled T / C1": [round(F.up.worst_fall(I7.on(S[("P", 0)], Wp)), 4), round(F.up.worst_fall(I7.on(S[("C1", 0)], Wp)), 4)]}
        print(p, json.dumps(res[p], default=str), flush=True)
    d = I7.on(S[("C1", 0)], frozenset(range(9, 33))); t = I7.on(S[("P", 0)], frozenset(range(9, 33)))
    pd.DataFrame({"T": t, "C1": d}).to_csv(Path(__file__).resolve().parent / "iter15_wf_daily_T_C1.csv.gz")
    (Path(__file__).resolve().parent / "iter15_candidate.json").write_text(json.dumps(res, indent=1, default=str))
