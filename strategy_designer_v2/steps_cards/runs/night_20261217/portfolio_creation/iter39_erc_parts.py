"""Iteration 39: honest frame, ERC weights on the four combinations (paying_k / paying_k + A2_k; brief order / largest
set), and C2 + ERC at rule 4's bar 0.5. Walk-forward.

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter39_erc_parts.py

Why this cannot leak: as iteration 29 (step 6 at step k on research records cut at the step's date; everything else on
common windows 1..k, covariances included; weights run on window k+1).
"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter7_pool as I7, iter8_four_splits as I8, iter28_wf_step6_research as I28, iter37_lookahead_solid as I37  # noqa: E402
import combine as cb  # noqa: E402


def step(k):
    F.clear(); WE, WJ = frozenset(range(1, k + 1)), frozenset([k + 1])
    dw = F.day_window(); cutoff = dw[dw <= k].index.max()
    s6 = {x: I28.step6_cut(x, cutoff) for x in I28.UNIVERSE}
    pay = {x for x, (o, c) in s6.items() if o and c}; wide = {x for x, (o, c) in s6.items() if o}
    out = {}
    for pname, kinds in (("paying_k", pay), ("paying_k + A2_k", wide)):
        a, b = I37.admitted(I28.UNIVERSE, WE, kinds)
        out[f"{pname}, brief, ERC"] = I8.weights(I8.chosen_of(a, b, WE), b, "ERC", WE)
        out[f"{pname}, largest set, ERC"] = I8.weights(I37.largest_set(a, b, WE), b, "ERC", WE)
    cb.RELATED = 0.5
    a, b = I37.admitted(I28.UNIVERSE, WE, wide); out["C2 + ERC at bar 0.5"] = I8.weights(I37.largest_set(a, b, WE), b, "ERC", WE)
    cb.RELATED = 0.6
    return k, {n: I7.on(F.portfolio(w), WJ) for n, w in out.items()}, {n: len(w) for n, w in out.items()}


if __name__ == "__main__":
    S, N = {}, {}
    with ProcessPoolExecutor(3) as ex:
        for k, ser, n in ex.map(step, range(8, 32)):
            print(k, n, flush=True)
            for key, s in ser.items():
                S.setdefault(key, []).append(s)
            for key, v in n.items():
                N.setdefault(key, []).append(v)
    S = {key: pd.concat(v).sort_index() for key, v in S.items()}; res = {"held mean": {k: round(float(np.mean(v)), 1) for k, v in N.items()}}
    for p, Wp in {"9-32": frozenset(range(9, 33)), "9-18": frozenset(range(9, 19)), "19-32": frozenset(range(19, 33))}.items():
        res[p] = {n: [I7.at20(I7.on(s, Wp)), round(cb.sharpe(I7.on(s, Wp)), 3)] for n, s in S.items()}
    print(json.dumps(res, indent=1)); (Path(__file__).resolve().parent / "iter39_erc_parts.json").write_text(json.dumps(res, indent=1))
