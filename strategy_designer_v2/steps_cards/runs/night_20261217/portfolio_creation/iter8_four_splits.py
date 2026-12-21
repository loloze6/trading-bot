"""Iteration 8: on four splits, rule 5 against EQ / IV / ERC (paired over 101 orders), and N4 / K-split / K-medoid
placed among the 101 orders of rule 4.

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter8_four_splits.py

Why this cannot leak: on each split every rule input (boxes, box t, correlations, the clustering, volatilities,
covariances) is read on the estimation windows only, the portfolio judged on the other windows; the kind and step 5's
answer on the common record are whole-record verdicts, alike for all.
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter3_one_bet as I3  # noqa: E402
import iter4_weights as I4  # noqa: E402
import iter6_rules_both_ways as I6  # noqa: E402
import iter7_pool as I7  # noqa: E402
import combine as cb  # noqa: E402

_x = {}
def x(k):
    if k not in _x:
        _x[k] = F.portfolio({k: 1.0})
    return _x[k]


def chosen_of(order, boxes, W):
    c = []
    for k in order:
        if not any((sh := set(boxes[o]) & set(boxes[k])) and F.related(o, k, {p for p, _ in sh}, W) for o in c):
            c.append(k)
    return c


def weights(chosen, boxes, how, WE):
    if how == "R5":
        return cb.rule5({k: boxes[k] for k in chosen})[0]
    Xm = I7.on(pd.concat({k: x(k) for k in chosen}, axis=1).fillna(0.0), WE)
    v = {"EQ": lambda: np.ones(len(chosen)), "IV": lambda: 1 / Xm.std().to_numpy(), "ERC": lambda: I4.erc(Xm.cov().to_numpy())}[how]()
    return dict(zip(chosen, v / v.sum()))


if __name__ == "__main__":
    out = {}
    for sname, (WE, WJ) in I7.SPLITS.items():
        adm, boxes = I6.admitted(I6.PAY, WE, ("paying",))
        rng = np.random.default_rng(20261217)
        orders = [list(adm)] + [list(rng.permutation(adm)) for _ in range(100)]
        rows, Tports = [], []
        for o in orders:
            c = chosen_of(o, boxes, WE); r = {"books": len(c)}
            d = {h: F.portfolio(weights(c, boxes, h, WE)) for h in ("R5", "EQ", "IV", "ERC")}
            Tports.append(d["R5"])
            for h, p in d.items():
                r[h] = I7.at20(I7.on(p, WJ)); r[h + " sharpe"] = cb.sharpe(I7.on(p, WJ))
                if h != "R5":
                    r[h + " won"], r["n"] = I7.windows_won(d["R5"], p, WJ)
            rows.append(r)
        R = pd.DataFrame(rows); s = {"admitted": len(adm), "R5 brief": R.R5[0],
                                     "R5 random 10/50/90": [round(float(np.percentile(R.R5[1:], q)), 4) for q in (10, 50, 90)]}
        for h in ("EQ", "IV", "ERC"):
            s[h] = {"orders above R5": f"{int((R[h] > R.R5).sum())} of 101", "mean difference": round(float((R[h] - R.R5).mean()), 4),
                    "Sharpe above": int((R[h + ' sharpe'] > R['R5 sharpe']).sum()), "windows won pooled": f"{int(R[h + ' won'].sum())} of {int(R.n.sum())}"}
        D = I3.distance(adm, boxes, WE); G = I3.clusters(adm, D, "complete"); idx = {k: i for i, k in enumerate(adm)}
        for name, w in (("N4", cb.rule5({k: boxes[k] for k in adm})[0]), ("K-split", I3.fill(G, boxes, "split")),
                        ("K-medoid", I3.fill(G, boxes, "medoid", D, idx))):
            p = F.portfolio(w); v = I7.at20(I7.on(p, WJ)); won = [I7.windows_won(t, p, WJ) for t in Tports]
            s[name] = {"at20": v, "percentile among R5's 100 random orders": round(float((R.R5[1:] < v).mean()), 2),
                       "windows won against the 101, pooled": f"{sum(a for a, _ in won)} of {sum(n for _, n in won)}",
                       "sharpe": round(cb.sharpe(I7.on(p, WJ)), 3), "R5 sharpe median": round(float(R['R5 sharpe'].median()), 3)}
        out[sname] = s; print(sname, json.dumps(s, default=str), flush=True)
    (Path(__file__).resolve().parent / "iter8_four_splits.json").write_text(json.dumps(out, indent=1, default=str))
