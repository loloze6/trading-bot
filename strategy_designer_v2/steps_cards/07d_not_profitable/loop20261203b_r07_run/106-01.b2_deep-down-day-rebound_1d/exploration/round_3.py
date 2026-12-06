import numpy as np, pandas as pd

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]
            r1 = c / c.shift(1) - 1
            z = r1 / r1.abs().rolling(60, min_periods=20).mean()
            fall = (-z).clip(lower=0)
            r5p = c.shift(1) / c.shift(6) - 1  # 5 days before the signal day
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "r1": r1, "z": z, "fall": fall, "r5p": r5p,
                "f1": c.shift(-1) / c - 1, "f3": c.shift(-3) / c - 1, "f5": c.shift(-5) / c - 1, "f10": c.shift(-10) / c - 1,
                "alloc": b["postRebalance_current_allocation"],
                "reg": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated"),
            })
            for k in [3, 5, 10]:
                d[f"mx{k}"] = fall.rolling(k, min_periods=1).max()
            d["fallx5"] = (fall * (-r5p).clip(lower=0) / r1.abs().rolling(60, min_periods=20).mean())
            d["mx3_fx5"] = d["fallx5"].rolling(3, min_periods=1).max()
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    for hz in [3, 5, 10]:
        A[f"x{hz}"] = A[f"f{hz}"] - A["coin"].map(A[A["pos"] % hz == 0].groupby("coin")[f"f{hz}"].mean())
    R = A[A["reg"]].dropna(subset=["f1", "z"]).copy()
    out = {}
    cost = 0.003
    sh = lambda x: x.mean() / x.std() * np.sqrt(365)
    def book(p):
        g = R.assign(p=p)
        g["turn"] = g.groupby(["coin", "win"])["p"].diff().abs().fillna(g["p"].abs())
        g["ret"] = g["p"] * g["f1"] - g["turn"] * cost / 2
        dly = g.groupby("day")["ret"].mean(); hold = g.groupby("day")["f1"].mean()
        loo = [sh(g[g.win != w].groupby("day")["ret"].mean()) - sh(g[g.win != w].groupby("day")["f1"].mean()) for w in g.win.unique()]
        cum = (1 + dly).cumprod(); dd = (cum / cum.cummax() - 1).min()
        return {"sharpe": sh(dly), "diff": sh(dly) - sh(hold), "min diff loo": min(loo), "mean bps": 1e4 * dly.mean(),
                "maxdd%": 100 * dd, "in pos": (g["p"] > 0).mean(), "turn/day": g["turn"].mean()}
    res = {"actual": book(R["alloc"].values)}
    for k in [3, 5, 10]:
        res[f"max fall last {k}d"] = book((R[f"mx{k}"] / 3).clip(upper=1).values * 0.35)
        res[f"max fall last {k}d, sqrt"] = book(np.sqrt((R[f"mx{k}"] / 3).clip(upper=1)).values * 0.35)
    res["fall x prior5d fall, 3d"] = book((R["mx3_fx5"] / 10).clip(upper=1).values * 0.35)
    out["books"] = pd.DataFrame(res).T
    # down days: excess by prior 5d fall tercile x fall size half, 3d grid
    G = R[(R["pos"] % 3 == 0)].dropna(subset=["x3", "r5p"]).copy()
    G["p5"] = pd.qcut(G["r5p"], 3, labels=["fell", "mid", "rose"])
    G["kind"] = np.where(G["r1"] >= 0, "up", np.where(G["fall"] > G.loc[G["r1"] < 0, "fall"].median(), "bigfall", "smallfall"))
    out["3d excess % by kind x prior 5d"] = G.groupby(["kind", "p5"])["x3"].agg(lambda x: 100 * x.mean()).unstack()
    out["n"] = G.groupby(["kind", "p5"]).size().unstack()
    # longer horizon by fall quartile (own grids)
    tab = {}
    for hz in [5, 10]:
        g = R[(R["pos"] % hz == 0) & (R["r1"] < 0)].dropna(subset=[f"x{hz}"])
        g = g.assign(q=pd.qcut(g["fall"], 2, labels=["small", "large"]))
        for q, v in g.groupby("q"):
            tab[f"{hz}d {q}"] = {"n": len(v), "mean%": 100 * v[f"x{hz}"].mean(), "t": v[f"x{hz}"].mean() / (v[f"x{hz}"].std() / np.sqrt(len(v)))}
    out["longer horizons by fall half"] = pd.DataFrame(tab).T
    return out
