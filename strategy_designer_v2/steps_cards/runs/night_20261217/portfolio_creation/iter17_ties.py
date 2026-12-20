"""Iteration 17 (a): minimum-degree order with random tie-breaks (20 paths), walk-forward, wider pool; against
today's rules (brief) and C1.

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter17_ties.py

Why this cannot leak: at each step k every input is read on windows 1..k, the weights run on window k+1 only.
"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter3_one_bet as I3, iter6_rules_both_ways as I6, iter7_pool as I7, iter8_four_splits as I8, iter12_min_degree as I12  # noqa: E402
import combine as cb  # noqa: E402

N = 20


def step(k):
    F.clear(); WE, WJ = frozenset(range(1, k + 1)), frozenset([k + 1]); out = {}
    adm, boxes = I6.admitted(I6.WIDE, WE, ("paying", "confirmed"))
    D = I3.distance(adm, boxes, WE); R = D <= 1 - cb.RELATED + 1e-12; np.fill_diagonal(R, False); deg = R.sum(axis=1)
    rng = np.random.default_rng(5000 + k)
    for i in range(N):
        tie = rng.random(len(adm)); order = [adm[j] for j in sorted(range(len(adm)), key=lambda j: (deg[j], tie[j]))]
        w = I12.build(order, boxes, WE); out[i] = I7.on(F.portfolio(w), WJ); out[("books", i)] = len(w)
    admP, boxesP = I6.admitted(I6.PAY, WE, ("paying",))
    out["T"] = I7.on(F.portfolio(I12.build(admP, boxesP, WE)), WJ)
    return k, out


if __name__ == "__main__":
    S = {}; books = []
    with ProcessPoolExecutor(3) as ex:
        for k, out in ex.map(step, range(8, 32)):
            for key, s in out.items():
                if isinstance(key, tuple):
                    books.append(s)
                else:
                    S.setdefault(key, []).append(s)
    S = {key: pd.concat(v).sort_index() for key, v in S.items()}; res = {"books mean": float(np.mean(books))}
    for p, Wp in {"9-32": frozenset(range(9, 33)), "9-18": frozenset(range(9, 19)), "19-32": frozenset(range(19, 33))}.items():
        t = I7.at20(I7.on(S["T"], Wp)); a = np.array([I7.at20(I7.on(S[i], Wp)) for i in range(N)])
        won = [I7.windows_won(I7.on(S["T"], Wp), I7.on(S[i], Wp), Wp) for i in range(N)]
        res[p] = {"today brief": t, "min-degree, random ties 10/50/90": [round(float(np.percentile(a, q)), 4) for q in (10, 50, 90)],
                  "paths above today": f"{int((a > t).sum())} of {N}", "windows won vs today, pooled": f"{sum(x for x, _ in won)} of {sum(n for _, n in won)}"}
        print(p, json.dumps(res[p], default=str), flush=True)
    (Path(__file__).resolve().parent / "iter17_ties.json").write_text(json.dumps(res, indent=1, default=str))
