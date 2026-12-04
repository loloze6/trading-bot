import numpy as np, pandas as pd

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]
            r1 = c / c.shift(1) - 1
            sc = r1.abs().rolling(60, min_periods=20).mean()
            z = r1 / sc
            vol = r1.rolling(60, min_periods=20).std()
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "r1": r1, "z": z, "vol": vol,
                "f1": c.shift(-1) / c - 1, "f3": c.shift(-3) / c - 1,
                "fc": b["forecast"], "alloc": b["postRebalance_current_allocation"],
                "reg": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated"),
            })
            # lagged signals for holding k days
            fall = (-z).clip(lower=0)
            d["fall"] = fall
            d["fall_l1"] = fall.shift(1); d["fall_l2"] = fall.shift(2)
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    R = A[A["reg"]].dropna(subset=["f1", "z"]).copy()
    out = {}
    # 1-day excess by fall quartile on every regime down day (1d grid = every bar)
    drift1 = A[A["pos"] % 1 == 0].groupby("coin")["f1"].mean()
    R["x1"] = R["f1"] - R["coin"].map(drift1)
    Rd = R[R["r1"] < 0].copy()
    Rd["q"] = pd.qcut(Rd["fall"], 4, labels=["small", "q2", "q3", "large"])
    out["1d excess by fall quartile (all regime down days)"] = Rd.groupby("q").agg(n=("x1", "size"), mean_pct=("x1", lambda x: 100 * x.mean()),
        t=("x1", lambda x: x.mean() / (x.std() / np.sqrt(len(x)))), fall_mean=("fall", "mean"))
    # day 2 and day 3 after a large fall (next-day returns of lagged signals)
    thr = Rd["fall"].quantile(0.75)
    tab = {}
    for lag, col in [(0, "fall"), (1, "fall_l1"), (2, "fall_l2")]:
        s = R[R[col] > thr]["x1"]
        tab[f"day {lag+1} after large fall"] = {"n": len(s), "mean%": 100 * s.mean(), "t": s.mean() / (s.std() / np.sqrt(len(s)))}
    out["path after large fall (1d excess)"] = pd.DataFrame(tab).T
    # Simple books on regime coin-days (vol-target-like size 0.35 cap), costs 0.30% round trip
    cost = 0.003
    def book(pos, name):
        g = R.assign(p=pos)
        g["turn"] = g.groupby(["coin", "win"])["p"].diff().abs().fillna(g["p"].abs())
        g["ret"] = g["p"] * g["f1"] - g["turn"] * cost / 2
        dly = g.groupby("day")["ret"].mean()
        hold = g.groupby("day")["f1"].mean()
        sh = lambda x: x.mean() / x.std() * np.sqrt(365)
        loo = []
        for w in sorted(g["win"].unique()):
            gg = g[g["win"] != w]
            loo.append(sh(gg.groupby("day")["ret"].mean()) - sh(gg.groupby("day")["f1"].mean()))
        return {"sharpe": sh(dly), "hold sharpe": sh(hold), "diff": sh(dly) - sh(hold), "min diff loo": min(loo),
                "mean bps": 1e4 * dly.mean(), "in pos share": (g["p"] > 0).mean(), "days": len(dly)}
    res = {}
    res["actual book"] = book(R["alloc"].values, "actual")
    f = R["fall"]
    res["prop fall, 1d"] = book((0.35 * f / 2).clip(upper=1.0).values, "")
    res["prop fall, 3d"] = book((0.35 * pd.concat([f, R["fall_l1"].fillna(0), R["fall_l2"].fillna(0)], axis=1).max(axis=1) / 2).clip(upper=1.0).values, "")
    big = (f - 1).clip(lower=0)
    res["excess of fall over usual, 1d"] = book((0.35 * big).clip(upper=1.0).values, "")
    res["excess of fall over usual, 3d"] = book((0.35 * pd.concat([big, (R["fall_l1"].fillna(0) - 1).clip(lower=0), (R["fall_l2"].fillna(0) - 1).clip(lower=0)], axis=1).max(axis=1)).clip(upper=1.0).values, "")
    res["hold always 1.0"] = book(np.ones(len(R)), "")
    out["books on regime days"] = pd.DataFrame(res).T
    # actual book's gain: by forecast size bucket of the decision bar
    R["fcb"] = pd.cut(R["fc"], [-0.1, 0.01, 1, 2, 3, 21], labels=["0", "0-1", "1-2", "2-3", ">3"])
    out["actual: gain and coin return by forecast bucket (bps)"] = R.groupby("fcb").agg(n=("f1", "size"),
        alloc=("alloc", "mean"), gain_bps=("f1", lambda x: 0), coin_bps=("f1", lambda x: 1e4 * x.mean()))
    out["actual: gain by forecast bucket"] = (1e4 * (R["alloc"] * R["f1"]).groupby(R["fcb"]).mean())
    out["share of fall>=1 among down days"] = (Rd["fall"] >= 1).mean()
    return out
