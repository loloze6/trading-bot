"""Iteration 32: the four splits in the honest frame: step 6 recomputed on the research records restricted to the days
of the estimation windows; today's rules (brief order and 20 random orders), C2, and ERC weights on both sets.

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter32_honest_splits.py

Why this cannot leak: on each split step 6 reads only research-record days that fall in the estimation windows (by
date); boxes, t, correlations, sets and covariances read the estimation windows of the common records; the portfolio
is judged on the other windows. Step 5 on the common record is the one whole-record verdict left.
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


def step6_on(k, WE):
    """step6_cut's checks on the research days whose common window is in WE."""
    b = I28.rframe(k); dw = F.day_window()
    keep = dw.reindex(pd.DatetimeIndex(b.day)).isin(WE).to_numpy()
    orig = I28.rframe
    try:
        I28.rframe = lambda _k, _b=b[keep]: _b
        return I28.step6_cut(k, b.day.max())
    finally:
        I28.rframe = orig


def split(sname):
    F.clear(); WE, WJ = I7.SPLITS[sname]
    s6 = {x: step6_on(x, WE) for x in I28.UNIVERSE}
    pay = {x for x, (o, c) in s6.items() if o and c}; wide = {x for x, (o, c) in s6.items() if o}
    admA, boxesA = I27.admitted(I28.UNIVERSE, WE, pay); admB, boxesB = I27.admitted(I28.UNIVERSE, WE, wide)
    D = I3.distance(admB, boxesB, WE); R = D <= 1 - cb.RELATED + 1e-12; np.fill_diagonal(R, False); st = np.where(R, 1 - D, 0).sum(axis=1)
    tB = [admB[i] for i in M.largest_independent_set(R, st)[0]]; tA = I8.chosen_of(admA, boxesA, WE)
    rng = np.random.default_rng(11000)
    rand = [I7.at20(I7.on(F.portfolio(I12.build(list(rng.permutation(admA)), boxesA, WE)), WJ)) for _ in range(N)]
    r = {"paying / A2 at the split": [len(pay), len(wide - pay)], "held today / C2": [len(tA), len(tB)],
         "today's random orders 10/50/90": [round(float(np.percentile(rand, q)), 4) for q in (10, 50, 90)]}
    ser = {}
    for name, t, bx_ in (("today", tA, boxesA), ("C2", tB, boxesB)):
        for h in ("R5", "ERC"):
            d = I7.on(F.portfolio(I8.weights(t, bx_, h, WE)), WJ); ser[(name, h)] = d
            r[f"{name} {h}"] = [I7.at20(d), round(cb.sharpe(d), 3)]
    r["C2 percentile among today's orders"] = round(float((np.array(rand) < r["C2 R5"][0]).mean()), 2)
    r["C2 windows won vs today brief"] = "%d of %d" % I7.windows_won(ser[("today", "R5")], ser[("C2", "R5")], WJ)
    r["C2+ERC windows won vs today brief"] = "%d of %d" % I7.windows_won(ser[("today", "R5")], ser[("C2", "ERC")], WJ)
    return sname, r


if __name__ == "__main__":
    res = {}
    with ProcessPoolExecutor(2) as ex:
        for sname, r in ex.map(split, list(I7.SPLITS)):
            res[sname] = r; print(sname, json.dumps(r), flush=True)
    (Path(__file__).resolve().parent / "iter32_honest_splits.json").write_text(json.dumps(res, indent=1))
