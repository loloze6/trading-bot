"""Iteration 5: weighting rules against rule 5, paired over 100 admitted sets (random orders of rule 4), both directions.

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter5_paired.py

Direction 1: every rule input (boxes, box t, correlations, volatilities, covariances) read on windows 1-18, judged on
19-32. Direction 2: every input read on 19-32, judged on 1-18. The kind and step 5's answer on the common record are
whole-record verdicts, alike for all. Why this cannot leak: in each direction the weights are fixed from one half and
the portfolio judged on the other half only.
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter4_weights as I4  # noqa: E402
import combine as cb  # noqa: E402

PAY = F.pool(("paying",))


def greedy(adm, boxes, windows):
    chosen = []
    for k in adm:
        if not any((sh := set(boxes[o]) & set(boxes[k])) and F.related(o, k, {p for p, _ in sh}, windows) for o in chosen):
            chosen.append(k)
    return chosen


_x = {}
def x(k):
    if k not in _x:
        _x[k] = F.portfolio({k: 1.0})
    return _x[k]


_pos = {}
def in_position_days(k):
    """The days the book holds a position on at least one coin at the previous close (its return that day is earned
    by a position)."""
    if k not in _pos:
        b = F.frame(k); b = b[b.ret.notna() & (b.prev_position.abs() > 1e-9)]
        _pos[k] = pd.DatetimeIndex(b.day.unique())
    return _pos[k]


def weights(chosen, boxes, how, est):
    if how == "R5":
        w, _ = cb.rule5({k: boxes[k] for k in chosen}); return w
    Xm = F.part(pd.concat({k: x(k) for k in chosen}, axis=1).fillna(0.0), est)
    if how == "EQ":
        v = np.ones(len(chosen))
    elif how == "IV":
        v = 1 / Xm.std().to_numpy()
    elif how == "IVin":
        v = np.array([1 / Xm[k].reindex(in_position_days(k).intersection(Xm.index)).std() for k in chosen])
    elif how == "ERC":
        v = I4.erc(Xm.cov().to_numpy())
    v = v / v.sum(); return dict(zip(chosen, v))


def window_beats(base, d, judged):
    b, n, _ = F.against(base, d, judged); return b, n


if __name__ == "__main__":
    HOW = ("R5", "EQ", "IV", "IVin", "ERC")
    out = {}
    for est, judged, W in (("first", "second", F.W_FIRST), ("second", "first", F.W_SECOND)):
        adm, boxes = F.admitted(PAY, W)
        rng = np.random.default_rng(20261217); rows = []
        orders = [list(adm)] + [list(rng.permutation(adm)) for _ in range(100)]
        for i, order in enumerate(orders):
            chosen = greedy(order, boxes, W); r = {"set": i, "books": len(chosen)}
            ds = {h: F.portfolio(weights(chosen, boxes, h, est)) for h in HOW}
            for h in HOW:
                p = F.part(ds[h], judged); a = F.up.at_fall(p)
                r[f"{h} at20"] = a["yearly"] if a else None; r[f"{h} sharpe"] = cb.sharpe(p)
                if h != "R5":
                    b, n = window_beats(ds["R5"], ds[h], judged); r[f"{h} wins"] = b; r["windows"] = n
            rows.append(r)
            if i % 20 == 0:
                print(est, "->", judged, i, {k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()}, flush=True)
        R = pd.DataFrame(rows); s = {"admitted": len(adm), "brief order (set 0)": rows[0]}
        for h in HOW[1:]:
            d = R[f"{h} at20"] - R["R5 at20"]
            s[h] = {"sets where it beats R5 at 20 %": f"{(d > 0).sum()} of {len(R)}", "mean difference": round(float(d.mean()), 4),
                    "median difference": round(float(d.median()), 4),
                    "sets where its Sharpe is above R5's": int((R[f"{h} sharpe"] > R["R5 sharpe"]).sum()),
                    "windows won, pooled": f"{int(R[f'{h} wins'].sum())} of {int(R['windows'].sum())}",
                    "mean at 20 %": round(float(R[f"{h} at20"].mean()), 4)}
        s["R5"] = {"mean at 20 %": round(float(R["R5 at20"].mean()), 4)}
        out[f"inputs on {est}, judged on {judged}"] = s
        R.to_csv(Path(__file__).resolve().parent / f"iter5_sets_{est}_to_{judged}.csv", index=False)
        print(json.dumps(s, indent=1, default=str), flush=True)
    (Path(__file__).resolve().parent / "iter5_paired.json").write_text(json.dumps(out, indent=1, default=str))
