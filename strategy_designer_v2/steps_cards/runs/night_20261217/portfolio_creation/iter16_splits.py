"""Iteration 16: C1 on the four splits against today's rules (brief order and 100 random orders), and the mechanism:
C1's books by kind, and how many are new bets (unrelated to every book today's rules hold, on the estimation windows).

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter16_splits.py

Why this cannot leak: on each split every input is read on the estimation windows only, the portfolio judged on the
other windows; the kind and step 5's answer on the common record are whole-record verdicts.
"""
import json, sys
from pathlib import Path
import numpy as np
from scipy.stats import binom
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter6_rules_both_ways as I6, iter7_pool as I7, iter8_four_splits as I8, iter12_min_degree as I12  # noqa: E402
import combine as cb  # noqa: E402

if __name__ == "__main__":
    res = {}
    for sname, (WE, WJ) in I7.SPLITS.items():
        F.clear()
        admP, boxesP = I6.admitted(I6.PAY, WE, ("paying",))
        rng = np.random.default_rng(20261217)
        orders = [list(admP)] + [list(rng.permutation(admP)) for _ in range(100)]
        Tch = [I8.chosen_of(o, boxesP, WE) for o in orders]
        Tp = [I7.on(F.portfolio(cb.rule5({x: boxesP[x] for x in c})[0]), WJ) for c in Tch]
        Ta = np.array([I7.at20(d) for d in Tp])
        admW, boxesW = I6.admitted(I6.WIDE, WE, ("paying", "confirmed")); lo, _, _, _ = I12.degree_orders(admW, boxesW, WE)
        w = I12.build(lo, boxesW, WE); d = I7.on(F.portfolio(w), WJ); v = I7.at20(d)
        won0, n = I7.windows_won(Tp[0], d, WJ); won_all = [I7.windows_won(t, d, WJ) for t in Tp[1:]]
        T0 = Tch[0]
        new = [x for x in w if not any((sh := set(boxesW[o]) & set(boxesW[x])) and F.related(o, x, {p for p, _ in sh}, WE) for o in T0 if o != x)]
        res[sname] = {"C1": v, "today brief": Ta[0], "today's 100 orders 10/50/90": [round(float(np.percentile(Ta[1:], q)), 4) for q in (10, 50, 90)],
                      "C1 percentile among today's orders": round(float((Ta[1:] < v).mean()), 2),
                      "C1 windows won vs today brief": f"{won0} of {n}", "luck": round(float(binom.sf(won0 - 1, n, 0.5)), 3),
                      "C1 windows won vs today's 100 orders, pooled": f"{sum(a for a, _ in won_all)} of {sum(b for _, b in won_all)}",
                      "Sharpe today brief / C1": [round(cb.sharpe(Tp[0]), 3), round(cb.sharpe(d), 3)],
                      "books today / C1": [len(T0), len(w)], "C1 books paying / only confirmed": [sum(F.ROWS[x]["kind"] == "paying" for x in w), sum(F.ROWS[x]["kind"] == "confirmed" for x in w)],
                      "C1 books also held today": sum(x in T0 for x in w),
                      "C1 books that are new bets (unrelated to all of today's)": len(new),
                      "of which only confirmed": sum(F.ROWS[x]["kind"] == "confirmed" for x in new)}
        print(sname, json.dumps(res[sname], default=str), flush=True)
    (Path(__file__).resolve().parent / "iter16_splits.json").write_text(json.dumps(res, indent=1, default=str))
