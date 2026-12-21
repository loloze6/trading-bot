"""Iteration 33: what ERC does to C2's weights and exposure (honest frame, the set and covariances read on windows
1-31, applied to all windows: descriptive). Weights' concentration; the mean gross position per coin-day at each
portfolio's own 20 %-fall scale (how much leverage each needs to reach the accepted fall).

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter33_erc_exposure.py

Why this cannot leak: descriptive; the set and weights are read on windows 1-31 (step 6 on research days up to window
31's end); nothing is judged.
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter3_one_bet as I3, iter7_pool as I7, iter8_four_splits as I8, iter12_min_degree as I12, iter27_wf_step6 as I27, iter28_wf_step6_research as I28, mis as M  # noqa: E402
import combine as cb  # noqa: E402


def gross(weights):
    """Mean over days of the mean over the portfolio's coins of sum_k w_k |position_k| (positions at the previous close)."""
    parts = []
    for k, w in weights.items():
        b = F.frame(k); b = b[b.ret.notna()]; b = b[~b.set_index(["day", "coin"]).index.duplicated()]
        parts.append(b.set_index(["day", "coin"]).prev_position.abs().fillna(0).rename(k) * w)
    G = pd.concat(parts, axis=1).sum(axis=1).groupby(level="day").mean()
    return float(G.mean())


if __name__ == "__main__":
    k = 31; WE = frozenset(range(1, k + 1)); dw = F.day_window(); cutoff = dw[dw <= k].index.max()
    s6 = {x: I28.step6_cut(x, cutoff) for x in I28.UNIVERSE}
    pay = {x for x, (o, c) in s6.items() if o and c}; wide = {x for x, (o, c) in s6.items() if o}
    admA, boxesA = I27.admitted(I28.UNIVERSE, WE, pay); admB, boxesB = I27.admitted(I28.UNIVERSE, WE, wide)
    D = I3.distance(admB, boxesB, WE); R = D <= 1 - cb.RELATED + 1e-12; np.fill_diagonal(R, False); st = np.where(R, 1 - D, 0).sum(axis=1)
    tB = [admB[i] for i in M.largest_independent_set(R, st)[0]]; tA = I8.chosen_of(admA, boxesA, WE)
    res = {}
    for name, t, bxs in (("today", tA, boxesA), ("C2", tB, boxesB)):
        for h in ("R5", "ERC"):
            w = I8.weights(t, bxs, h, WE); s = sum(w.values()); wn = np.array(sorted([v / s for v in w.values()], reverse=True))
            d = F.portfolio(w); a = F.up.at_fall(d)
            res[f"{name} {h}"] = {"books": len(w), "largest weight share": round(float(wn[0]), 3), "top 5 share": round(float(wn[:5].sum()), 3),
                                  "effective number (1 / sum of squared shares)": round(float(1 / (wn ** 2).sum()), 1),
                                  "scale at a 20 % fall (all windows)": a["scale"], "sum of weights": round(s, 3),
                                  "mean gross position per coin-day at that scale": round(gross(w) * a["scale"], 3),
                                  "top 3": {F.short(x): round(v / s, 3) for x, v in sorted(w.items(), key=lambda kv: -kv[1])[:3]}}
            print(name, h, json.dumps(res[f"{name} {h}"]), flush=True)
    (Path(__file__).resolve().parent / "iter33_erc_exposure.json").write_text(json.dumps(res, indent=1))
