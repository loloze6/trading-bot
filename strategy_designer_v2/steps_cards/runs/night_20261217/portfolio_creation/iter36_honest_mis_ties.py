"""Iteration 36: honest frame, the exact largest independent set with 20 random tie-breaks (a random second weight),
rule 5 and ERC on each, walk-forward.

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter36_honest_mis_ties.py

Why this cannot leak: as iteration 29.
"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter3_one_bet as I3, iter7_pool as I7, iter8_four_splits as I8, iter27_wf_step6 as I27, iter28_wf_step6_research as I28, mis as M  # noqa: E402
import combine as cb  # noqa: E402

N = 20


def step(k):
    F.clear(); WE, WJ = frozenset(range(1, k + 1)), frozenset([k + 1])
    dw = F.day_window(); cutoff = dw[dw <= k].index.max()
    s6 = {x: I28.step6_cut(x, cutoff) for x in I28.UNIVERSE}
    wide = {x for x, (o, c) in s6.items() if o}
    adm, boxes = I27.admitted(I28.UNIVERSE, WE, wide)
    D = I3.distance(adm, boxes, WE); R = D <= 1 - cb.RELATED + 1e-12; np.fill_diagonal(R, False); st = np.where(R, 1 - D, 0).sum(axis=1)
    rng = np.random.default_rng(15000 + k); out, sizes = {}, []
    for i in range(N + 1):
        weight = st if i == 0 else rng.random(len(adm)) * st.max()
        held = [adm[j] for j in M.largest_independent_set(R, weight)[0]]; sizes.append(len(held))
        for h in ("R5", "ERC"):
            out[(i, h)] = I7.on(F.portfolio(I8.weights(held, boxes, h, WE)), WJ)
    return k, out, sizes


if __name__ == "__main__":
    S, sizes = {}, []
    with ProcessPoolExecutor(3) as ex:
        for k, out, sz in ex.map(step, range(8, 32)):
            print(k, sz[:3], flush=True); sizes.append(sz)
            for key, s in out.items():
                S.setdefault(key, []).append(s)
    S = {key: pd.concat(v).sort_index() for key, v in S.items()}
    res = {"set size, mean (C2 tie / random ties)": [round(float(np.mean([s[0] for s in sizes])), 1), round(float(np.mean([np.mean(s[1:]) for s in sizes])), 1)]}
    for p, Wp in {"9-32": frozenset(range(9, 33)), "9-18": frozenset(range(9, 19)), "19-32": frozenset(range(19, 33))}.items():
        r = {}
        for h in ("R5", "ERC"):
            a = np.array([I7.at20(I7.on(S[(i, h)], Wp)) for i in range(1, N + 1)])
            r[h] = {"C2's tie-break": I7.at20(I7.on(S[(0, h)], Wp)), "random ties 10/50/90": [round(float(np.percentile(a, q)), 4) for q in (10, 50, 90)],
                    "C2's percentile": round(float((a < I7.at20(I7.on(S[(0, h)], Wp))).mean()), 2)}
        e = np.array([I7.at20(I7.on(S[(i, "ERC")], Wp)) for i in range(1, N + 1)]); f = np.array([I7.at20(I7.on(S[(i, "R5")], Wp)) for i in range(1, N + 1)])
        r["ERC above R5 on random-tie paths"] = f"{int((e > f).sum())} of {N}"
        res[p] = r
    print(json.dumps(res, indent=1)); (Path(__file__).resolve().parent / "iter36_honest_mis_ties.json").write_text(json.dumps(res, indent=1))
