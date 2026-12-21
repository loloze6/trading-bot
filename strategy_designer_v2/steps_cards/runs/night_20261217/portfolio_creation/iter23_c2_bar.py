"""Iteration 23: C2 (wider pool, largest independent set, rule 5) with rule 4's bar at 0.5 and 0.7, walk-forward,
against today's rules (bar 0.6, brief order).

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter23_c2_bar.py

Why this cannot leak: at each step k every input is read on windows 1..k, the weights run on window k+1 only.
"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import binom
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter3_one_bet as I3, iter6_rules_both_ways as I6, iter7_pool as I7, iter12_min_degree as I12, mis as M  # noqa: E402
import combine as cb  # noqa: E402


def task(arg):
    bar, k = arg; F.clear(); WE, WJ = frozenset(range(1, k + 1)), frozenset([k + 1])
    if bar == "today":
        cb.RELATED = 0.6; admP, boxesP = I6.admitted(I6.PAY, WE, ("paying",))
        return bar, k, I7.on(F.portfolio(I12.build(admP, boxesP, WE)), WJ), None
    cb.RELATED = bar
    adm, boxes = I6.admitted(I6.WIDE, WE, ("paying", "confirmed"))
    D = I3.distance(adm, boxes, WE); R = D <= 1 - bar + 1e-12; np.fill_diagonal(R, False); st = np.where(R, 1 - D, 0).sum(axis=1)
    held = [adm[i] for i in M.largest_independent_set(R, st)[0]]
    return bar, k, I7.on(F.portfolio(cb.rule5({x: boxes[x] for x in held})[0]), WJ), len(held)


if __name__ == "__main__":
    S, n = {}, {}
    with ProcessPoolExecutor(2) as ex:
        for bar, k, s, nb in ex.map(task, [(b, k) for b in ("today", 0.5, 0.7) for k in range(8, 32)]):
            S.setdefault(bar, []).append(s); n.setdefault(bar, []).append(nb)
    S = {b: pd.concat(v).sort_index() for b, v in S.items()}; res = {"held mean": {str(b): float(np.mean(v)) for b, v in n.items() if b != "today"}}
    for p, Wp in {"9-32": frozenset(range(9, 33)), "9-18": frozenset(range(9, 19)), "19-32": frozenset(range(19, 33))}.items():
        r = {"today": I7.at20(I7.on(S["today"], Wp))}
        for b in (0.5, 0.7):
            d = I7.on(S[b], Wp); won, nw = I7.windows_won(I7.on(S["today"], Wp), d, Wp)
            r[f"C2 at {b}"] = {"at20": I7.at20(d), "sharpe": round(cb.sharpe(d), 3), "won vs today": f"{won} of {nw}", "luck": round(float(binom.sf(won - 1, nw, 0.5)), 3)}
        res[p] = r
    print(json.dumps(res, indent=1)); (Path(__file__).resolve().parent / "iter23_c2_bar.json").write_text(json.dumps(res, indent=1))
