"""Iteration 7: pool P (paying) against Wd (paying + confirmed), order-free structures, four splits.

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter7_pool.py

Why this cannot leak: on each split every rule input (boxes, box t, correlations, the clustering) is read on the
estimation windows only and the portfolio judged on the other windows; the kind and step 5's answer on the common
record are whole-record verdicts, alike for all.
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import binom
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter3_one_bet as I3  # noqa: E402
import iter6_rules_both_ways as I6  # noqa: E402
import combine as cb  # noqa: E402

ODD, EVEN = frozenset(range(1, 33, 2)), frozenset(range(2, 33, 2))
SPLITS = {"1-18 -> 19-32": (F.W_FIRST, F.W_SECOND), "19-32 -> 1-18": (F.W_SECOND, F.W_FIRST),
          "odd -> even": (ODD, EVEN), "even -> odd": (EVEN, ODD)}


def on(d, W):
    w = F.day_window().reindex(d.index); return d[w.isin(W).to_numpy()]


def at20(d):
    a = F.up.at_fall(d); return a["yearly"] if a else None


def windows_won(base, d, W):
    a, b = on(base, W), on(d, W)
    ka, kb = F.up.at_fall(a)["scale"], F.up.at_fall(b)["scale"]
    wa = (1 + a * ka).groupby(F.day_window().reindex(a.index).to_numpy()).prod() - 1
    wb = (1 + b * kb).groupby(F.day_window().reindex(b.index).to_numpy()).prod() - 1
    j = wa.index.intersection(wb.index); n = len(j); won = int((wb[j] > wa[j] + 1e-12).sum())
    return won, n


def structures(keys, kinds, W):
    adm, boxes = I6.admitted(keys, W, kinds)
    D = I3.distance(adm, boxes, W); G = I3.clusters(adm, D, "complete"); idx = {k: i for i, k in enumerate(adm)}
    return len(adm), len(G), {"N4": cb.rule5({k: boxes[k] for k in adm})[0], "K-split": I3.fill(G, boxes, "split"),
                              "K-medoid": I3.fill(G, boxes, "medoid", D, idx)}


if __name__ == "__main__":
    out = {}
    for sname, (WE, WJ) in SPLITS.items():
        nP, gP, SP = structures(I6.PAY, ("paying",), WE)
        nW, gW, SW = structures(I6.WIDE, ("paying", "confirmed"), WE)
        r = {"admitted P / Wd": [nP, nW], "bets P / Wd": [gP, gW]}
        for s in SP:
            dP, dW = F.portfolio(SP[s]), F.portfolio(SW[s])
            won, n = windows_won(dP, dW, WJ)
            r[s] = {"P": at20(on(dP, WJ)), "Wd": at20(on(dW, WJ)), "Sharpe P / Wd": [round(cb.sharpe(on(dP, WJ)), 3), round(cb.sharpe(on(dW, WJ)), 3)],
                    "Wd wins windows": f"{won} of {n}", "luck": round(float(binom.sf(won - 1, n, 0.5)), 3)}
        out[sname] = r; print(sname, json.dumps(r, default=str), flush=True)
    (Path(__file__).resolve().parent / "iter7_pool.json").write_text(json.dumps(out, indent=1, default=str))
