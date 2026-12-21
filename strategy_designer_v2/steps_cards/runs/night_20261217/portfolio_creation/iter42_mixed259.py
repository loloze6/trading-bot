"""Iteration 42: all 259 books; step 6 at step k (research records cut at the step's date) for the 197 with a research
chart, the register's kind for the other 62 (their lookahead kept); today's rules, C2, C2 + ERC; walk-forward.

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter42_mixed259.py

Why this cannot leak beyond what is stated: as iteration 29 for the 197; the 62 carry the register's whole-record
verdict, named.
"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import binom
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter7_pool as I7, iter8_four_splits as I8, iter28_wf_step6_research as I28, iter37_lookahead_solid as I37  # noqa: E402
import combine as cb  # noqa: E402

ALL = F.pool(("paying", "confirmed")); REST = [k for k in ALL if k not in set(I28.UNIVERSE)]


def step(k):
    F.clear(); WE, WJ = frozenset(range(1, k + 1)), frozenset([k + 1])
    dw = F.day_window(); cutoff = dw[dw <= k].index.max()
    s6 = {x: I28.step6_cut(x, cutoff) for x in I28.UNIVERSE}
    pay = {x for x, (o, c) in s6.items() if o and c} | {x for x in REST if F.ROWS[x]["kind"] == "paying"}
    wide = {x for x, (o, c) in s6.items() if o} | set(REST)
    a, b = I37.admitted(ALL, WE, pay); t = I8.chosen_of(a, b, WE)
    a2, b2 = I37.admitted(ALL, WE, wide); h = I37.largest_set(a2, b2, WE)
    W = {"today": cb.rule5({x: b[x] for x in t})[0], "C2": I8.weights(h, b2, "R5", WE), "C2+ERC": I8.weights(h, b2, "ERC", WE)}
    return k, {n: I7.on(F.portfolio(w), WJ) for n, w in W.items()}


if __name__ == "__main__":
    S = {}
    with ProcessPoolExecutor(3) as ex:
        for k, ser in ex.map(step, range(8, 32)):
            for n, s in ser.items():
                S.setdefault(n, []).append(s)
    S = {n: pd.concat(v).sort_index() for n, v in S.items()}; res = {"books": len(ALL), "without a research chart": len(REST)}
    for p, Wp in {"9-32": frozenset(range(9, 33)), "9-18": frozenset(range(9, 19)), "19-32": frozenset(range(19, 33))}.items():
        r = {}
        for n, s in S.items():
            d = I7.on(s, Wp); r[n] = {"at20": I7.at20(d), "sharpe": round(cb.sharpe(d), 3)}
            if n != "today":
                w, m = I7.windows_won(I7.on(S["today"], Wp), d, Wp); r[n].update({"won": f"{w} of {m}", "luck": round(float(binom.sf(w - 1, m, .5)), 3)})
        res[p] = r
    print(json.dumps(res, indent=1)); (Path(__file__).resolve().parent / "iter42_mixed259.json").write_text(json.dumps(res, indent=1))
