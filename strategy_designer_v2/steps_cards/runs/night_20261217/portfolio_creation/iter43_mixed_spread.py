"""Iteration 43: mixed frame (all 259 books; step 6 at step k for the 197 with a research chart, the register's kind
for 62): today's rules over 20 random orders; C2's largest set over 20 random tie-breaks, rule 5 and ERC; walk-forward.

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter43_mixed_spread.py

Why this cannot leak beyond what is stated: as iteration 42.
"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter3_one_bet as I3, iter7_pool as I7, iter8_four_splits as I8, iter12_min_degree as I12, iter28_wf_step6_research as I28, iter37_lookahead_solid as I37, iter42_mixed259 as I42, mis as M  # noqa: E402
import combine as cb  # noqa: E402

N = 20


def step(k):
    F.clear(); WE, WJ = frozenset(range(1, k + 1)), frozenset([k + 1])
    dw = F.day_window(); cutoff = dw[dw <= k].index.max()
    s6 = {x: I28.step6_cut(x, cutoff) for x in I28.UNIVERSE}
    pay = {x for x, (o, c) in s6.items() if o and c} | {x for x in I42.REST if F.ROWS[x]["kind"] == "paying"}
    wide = {x for x, (o, c) in s6.items() if o} | set(I42.REST)
    a, b = I37.admitted(I42.ALL, WE, pay); a2, b2 = I37.admitted(I42.ALL, WE, wide)
    D = I3.distance(a2, b2, WE); R = D <= 1 - cb.RELATED + 1e-12; np.fill_diagonal(R, False); st = np.where(R, 1 - D, 0).sum(axis=1)
    rng = np.random.default_rng(17000 + k); out = {}
    for i in range(N):
        out[("today", i)] = I7.on(F.portfolio(I12.build(list(rng.permutation(a)), b, WE)), WJ)
        h = [a2[j] for j in M.largest_independent_set(R, rng.random(len(a2)) * st.max())[0]]
        out[("C2 R5", i)] = I7.on(F.portfolio(I8.weights(h, b2, "R5", WE)), WJ)
        out[("C2 ERC", i)] = I7.on(F.portfolio(I8.weights(h, b2, "ERC", WE)), WJ)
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
        A = {n: np.array([I7.at20(I7.on(S[(n, i)], Wp)) for i in range(N)]) for n in ("today", "C2 R5", "C2 ERC")}
        r = {n: [round(float(np.percentile(v, q)), 4) for q in (10, 50, 90)] for n, v in A.items()}
        r["C2 R5 paths above today's 90th"] = f"{int((A['C2 R5'] > np.percentile(A['today'], 90)).sum())} of {N}"
        r["C2 ERC paths above today's 90th"] = f"{int((A['C2 ERC'] > np.percentile(A['today'], 90)).sum())} of {N}"
        r["ERC above R5 (same set)"] = f"{int((A['C2 ERC'] > A['C2 R5']).sum())} of {N}"
        res[p] = r
    print(json.dumps(res, indent=1)); (Path(__file__).resolve().parent / "iter43_mixed_spread.json").write_text(json.dumps(res, indent=1))
