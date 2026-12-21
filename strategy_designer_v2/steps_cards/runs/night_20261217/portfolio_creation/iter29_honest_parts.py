"""Iteration 29: in the honest frame (197 books; step 6 at step k on the research records cut at the step's date),
today's rules against C2 and its parts: the largest set on paying_k only, no step 6, the pool alone.

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter29_honest_parts.py

Why this cannot leak: at step k step 6 reads research-record days up to the last day of common window k; boxes, t,
correlations and sets read common windows 1..k; the weights run on window k+1 only; step 5 on the common record is the
one whole-record verdict left.
"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import binom
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter7_pool as I7, iter12_min_degree as I12, iter27_wf_step6 as I27, iter28_wf_step6_research as I28  # noqa: E402
import combine as cb  # noqa: E402

V = {"A today (paying_k, brief)": ("pay", "brief"), "B C2 (paying_k + A2_k, largest)": ("wide", "largest"),
     "C paying_k, largest": ("pay", "largest"), "D no step 6, largest": ("all", "largest"), "E paying_k + A2_k, brief": ("wide", "brief")}


def step(k):
    F.clear(); WE, WJ = frozenset(range(1, k + 1)), frozenset([k + 1])
    dw = F.day_window(); cutoff = dw[dw <= k].index.max()
    s6 = {x: I28.step6_cut(x, cutoff) for x in I28.UNIVERSE}
    pools = {"pay": {x for x, (o, c) in s6.items() if o and c}, "wide": {x for x, (o, c) in s6.items() if o}, "all": set(I28.UNIVERSE)}
    out, n = {}, {}
    for name, (pool, how) in V.items():
        adm, boxes = I27.admitted(I28.UNIVERSE, WE, pools[pool])
        w = (I12.build(adm, boxes, WE) if how == "brief" else I27.largest(adm, boxes, WE)) if adm else {}
        out[name] = I7.on(F.portfolio(w), WJ) if w else None; n[name] = len(w)
    return k, out, n


if __name__ == "__main__":
    S, N = {}, {}
    with ProcessPoolExecutor(3) as ex:
        for k, out, n in ex.map(step, range(8, 32)):
            print(k, n, flush=True)
            for key, s in out.items():
                if s is not None:
                    S.setdefault(key, []).append(s)
                N.setdefault(key, []).append(n[key])
    S = {key: pd.concat(v).sort_index() for key, v in S.items()}; base = "A today (paying_k, brief)"
    res = {"held mean": {key: round(float(np.mean(v)), 1) for key, v in N.items()}}
    for p, Wp in {"9-32": frozenset(range(9, 33)), "9-18": frozenset(range(9, 19)), "19-32": frozenset(range(19, 33))}.items():
        r = {}
        for key, s in S.items():
            d = I7.on(s, Wp); r[key] = {"at20": I7.at20(d), "sharpe": round(cb.sharpe(d), 3)}
            if key != base:
                won, nw = I7.windows_won(I7.on(S[base], Wp), d, Wp); r[key].update({"won vs A": f"{won} of {nw}", "luck": round(float(binom.sf(won - 1, nw, 0.5)), 3)})
        res[p] = r
    print(json.dumps(res, indent=1)); (Path(__file__).resolve().parent / "iter29_honest_parts.json").write_text(json.dumps(res, indent=1))
