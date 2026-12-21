"""Iteration 31: honest frame, ERC against rule 5, paired over 20 paths: C2-like sets (wider pool at step k,
minimum-degree order with random tie-breaks) and today's sets (rule 4's random orders).

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter31_honest_erc.py

Why this cannot leak: as iteration 29 (step 6 at step k on research records cut at the step's date; everything else
on common windows 1..k, covariances included; weights run on window k+1).
"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter3_one_bet as I3, iter7_pool as I7, iter8_four_splits as I8, iter12_min_degree as I12, iter27_wf_step6 as I27, iter28_wf_step6_research as I28  # noqa: E402
import combine as cb  # noqa: E402

N = 20


def step(k):
    F.clear(); WE, WJ = frozenset(range(1, k + 1)), frozenset([k + 1])
    dw = F.day_window(); cutoff = dw[dw <= k].index.max()
    s6 = {x: I28.step6_cut(x, cutoff) for x in I28.UNIVERSE}
    pay = {x for x, (o, c) in s6.items() if o and c}; wide = {x for x, (o, c) in s6.items() if o}
    out = {}
    admA, boxesA = I27.admitted(I28.UNIVERSE, WE, pay); admB, boxesB = I27.admitted(I28.UNIVERSE, WE, wide)
    D = I3.distance(admB, boxesB, WE); R = D <= 1 - cb.RELATED + 1e-12; np.fill_diagonal(R, False); deg = R.sum(axis=1)
    rng = np.random.default_rng(9000 + k)
    for i in range(N):
        tA = I8.chosen_of(list(rng.permutation(admA)), boxesA, WE)
        tie = rng.random(len(admB)); tB = I8.chosen_of([admB[j] for j in sorted(range(len(admB)), key=lambda j: (deg[j], tie[j]))], boxesB, WE)
        for h in ("R5", "ERC"):
            out[("A", i, h)] = I7.on(F.portfolio(I8.weights(tA, boxesA, h, WE)), WJ)
            out[("B", i, h)] = I7.on(F.portfolio(I8.weights(tB, boxesB, h, WE)), WJ)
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
        r = {}
        for s, name in (("A", "today's sets"), ("B", "C2-like sets")):
            r5 = np.array([I7.at20(I7.on(S[(s, i, "R5")], Wp)) for i in range(N)]); er = np.array([I7.at20(I7.on(S[(s, i, "ERC")], Wp)) for i in range(N)])
            sh5 = np.array([cb.sharpe(I7.on(S[(s, i, "R5")], Wp)) for i in range(N)]); she = np.array([cb.sharpe(I7.on(S[(s, i, "ERC")], Wp)) for i in range(N)])
            won = np.sum([I7.windows_won(I7.on(S[(s, i, "R5")], Wp), I7.on(S[(s, i, "ERC")], Wp), Wp) for i in range(N)], axis=0)
            r[name] = {"rule 5 10/50/90": [round(float(np.percentile(r5, q)), 4) for q in (10, 50, 90)],
                       "ERC 10/50/90": [round(float(np.percentile(er, q)), 4) for q in (10, 50, 90)],
                       "paths where ERC is above rule 5": f"{int((er > r5).sum())} of {N}", "mean difference": round(float((er - r5).mean()), 4),
                       "Sharpe above": int((she > sh5).sum()), "ERC windows won, pooled": f"{int(won[0])} of {int(won[1])}"}
        res[p] = r
    print(json.dumps(res, indent=1)); (Path(__file__).resolve().parent / "iter31_honest_erc.json").write_text(json.dumps(res, indent=1))
