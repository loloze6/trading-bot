"""Iteration 30: in the honest frame, today's rules over 20 random orders of rule 4 (the spread), C2, and the weights
(rule 5, equal, ERC) on today's and C2's sets.

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter30_honest_spread.py

Why this cannot leak: as iteration 29 (step 6 at step k on research records cut at the step's date; everything else
on common windows 1..k; weights run on window k+1).
"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter3_one_bet as I3, iter7_pool as I7, iter8_four_splits as I8, iter12_min_degree as I12, iter27_wf_step6 as I27, iter28_wf_step6_research as I28, mis as M  # noqa: E402
import combine as cb  # noqa: E402

N = 20


def step(k):
    F.clear(); WE, WJ = frozenset(range(1, k + 1)), frozenset([k + 1])
    dw = F.day_window(); cutoff = dw[dw <= k].index.max()
    s6 = {x: I28.step6_cut(x, cutoff) for x in I28.UNIVERSE}
    pay = {x for x, (o, c) in s6.items() if o and c}; wide = {x for x, (o, c) in s6.items() if o}
    out = {}
    admA, boxesA = I27.admitted(I28.UNIVERSE, WE, pay)
    rng = np.random.default_rng(7000 + k)
    for i in range(N):
        out[("A random", i)] = I7.on(F.portfolio(I12.build(list(rng.permutation(admA)), boxesA, WE)), WJ)
    tA = I8.chosen_of(admA, boxesA, WE)
    admB, boxesB = I27.admitted(I28.UNIVERSE, WE, wide)
    D = I3.distance(admB, boxesB, WE); R = D <= 1 - cb.RELATED + 1e-12; np.fill_diagonal(R, False); st = np.where(R, 1 - D, 0).sum(axis=1)
    tB = [admB[i] for i in M.largest_independent_set(R, st)[0]]
    for h in ("R5", "EQ", "ERC"):
        out[("A", h)] = I7.on(F.portfolio(I8.weights(tA, boxesA, h, WE)), WJ)
        out[("B", h)] = I7.on(F.portfolio(I8.weights(tB, boxesB, h, WE)), WJ)
    return k, out


if __name__ == "__main__":
    S = {}
    with ProcessPoolExecutor(3) as ex:
        for k, out in ex.map(step, range(8, 32)):
            print(k, flush=True)
            for key, s in out.items():
                S.setdefault(key, []).append(s)
    S = {key: pd.concat(v).sort_index() for key, v in S.items()}; res = {}
    for p, Wp in {"9-32": frozenset(range(9, 33)), "9-18": frozenset(range(9, 19)), "19-32": frozenset(range(19, 33))}.items():
        a = np.array([I7.at20(I7.on(S[("A random", i)], Wp)) for i in range(N)])
        b = I7.at20(I7.on(S[("B", "R5")], Wp))
        r = {"today's random orders 10/50/90": [round(float(np.percentile(a, q)), 4) for q in (10, 50, 90)],
             "today brief": I7.at20(I7.on(S[("A", "R5")], Wp)), "C2": b, "C2 percentile among today's orders": round(float((a < b).mean()), 2),
             "C2 windows won vs today's 20 orders, pooled": "%d of %d" % tuple(np.sum([I7.windows_won(I7.on(S[("A random", i)], Wp), I7.on(S[("B", "R5")], Wp), Wp) for i in range(N)], axis=0))}
        for s in ("A", "B"):
            for h in ("R5", "EQ", "ERC"):
                d = I7.on(S[(s, h)], Wp); r[f"{s} {h}"] = [I7.at20(d), round(cb.sharpe(d), 3)]
        res[p] = r
    print(json.dumps(res, indent=1)); (Path(__file__).resolve().parent / "iter30_honest_spread.json").write_text(json.dumps(res, indent=1))
