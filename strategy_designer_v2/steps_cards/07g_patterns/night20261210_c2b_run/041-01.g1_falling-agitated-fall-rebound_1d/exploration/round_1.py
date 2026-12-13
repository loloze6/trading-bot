def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd30 = r.rolling(30, min_periods=20).std()
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b))})
            d["ts"] = pd.to_datetime(b["timestamp"])
            d["r"] = r
            d["z1"] = r / sd30
            rng = (b["high"] - b["low"]).astype(float)
            d["cl"] = ((c - b["low"]) / rng.replace(0, np.nan))
            d["z5"] = (c / c.shift(5) - 1) / (sd30 * np.sqrt(5))
            d["z20"] = (c / c.shift(20) - 1) / (sd30 * np.sqrt(20))
            d["dd60"] = c / c.rolling(60, min_periods=30).max() - 1
            d["vratio"] = r.rolling(10).std() / r.rolling(60, min_periods=40).std()
            for h in (1, 3, 5, 10):
                d[f"f{h}"] = c.shift(-h) / c - 1
            d["inreg"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            d["alloc"] = b["postRebalance_current_allocation"].astype(float)
            d["n"] = len(b)
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    # drift per coin per horizon from non-overlapping grid over all windows
    drift = {}
    for h in (1, 3, 5, 10):
        g = D[(D.pos % h == 0)]
        drift[h] = g.groupby("coin")[f"f{h}"].mean()
    for h in (1, 3, 5, 10):
        D[f"x{h}"] = D[f"f{h}"] - D["coin"].map(drift[h])
    R = D[D.inreg]
    out["regime bars per coin"] = R.groupby("coin").size()

    def bucket_table(var, h, q=5, sub=None):
        S = R if sub is None else sub
        S = S[(S.pos % h == 0)].dropna(subset=[var, f"x{h}"])
        S = S.assign(b=pd.qcut(S[var], q, labels=False, duplicates="drop"))
        t = S.groupby("b").agg(lo=(var, "min"), hi=(var, "max"), n=(f"x{h}", "size"),
                               mean_x=(f"x{h}", "mean"), sd=(f"x{h}", "std"))
        t["t"] = t.mean_x / (t.sd / np.sqrt(t.n))
        return t.drop(columns="sd")

    for h in (1, 3, 5, 10):
        out[f"z1 quintiles -> x{h}"] = bucket_table("z1", h)
    for h in (3, 5, 10):
        out[f"z5 quintiles -> x{h}"] = bucket_table("z5", h)
        out[f"z20 quintiles -> x{h}"] = bucket_table("z20", h)
        out[f"dd60 quintiles -> x{h}"] = bucket_table("dd60", h)
        out[f"vratio quintiles -> x{h}"] = bucket_table("vratio", h)
    down = R[R.r < 0]
    for h in (1, 3):
        out[f"close loc on down days -> x{h}"] = bucket_table("cl", h, q=4, sub=down)
    out["close loc all regime days -> x1"] = bucket_table("cl", 1, q=4)
    wd = R.dropna(subset=["x1"]).assign(wd=lambda x: x.ts.dt.weekday)
    t = wd.groupby("wd")["x1"].agg(["size", "mean", "std"]); t["t"] = t["mean"] / (t["std"] / np.sqrt(t["size"]))
    out["weekday x1 in regime"] = t
    # book: daily pnl from alloc in regime
    R2 = R.dropna(subset=["f1"]).assign(g=lambda x: x.alloc * x.f1)
    held = R2[R2.alloc.abs() > 1e-9]
    out["held bars, mean gain, t"] = pd.Series({"n": len(held), "mean": held.g.mean(),
                                                "t": held.g.mean() / (held.g.std() / np.sqrt(len(held)))})
    # largest gains/losses: what preceded them
    q = held.g.quantile([0.05, 0.95])
    lo = held[held.g <= q.iloc[0]]; hi = held[held.g >= q.iloc[1]]
    out["before worst/best held bars"] = pd.DataFrame({
        "worst": lo[["z1", "z5", "z20", "dd60", "vratio", "cl"]].mean(),
        "best": hi[["z1", "z5", "z20", "dd60", "vratio", "cl"]].mean(),
        "all": held[["z1", "z5", "z20", "dd60", "vratio", "cl"]].mean()})
    # year
    yy = R[(R.pos % 5 == 0)].dropna(subset=["x5", "z20"]).assign(y=lambda x: x.ts.dt.year)
    out["by year: n, mean x5, corr(z20,x5)"] = yy.groupby("y").apply(
        lambda g: pd.Series({"n": len(g), "mx5": g.x5.mean(), "corr": g.z20.corr(g.x5)}))
    # correlations with t, per horizon
    cr = {}
    for v in ("z1", "z5", "z20", "dd60", "vratio", "cl"):
        for h in (1, 3, 5, 10):
            S = R[(R.pos % h == 0)].dropna(subset=[v, f"x{h}"])
            rr = S[v].corr(S[f"x{h}"]); n = len(S)
            cr[(v, h)] = (n, rr, rr * np.sqrt((n - 2) / (1 - rr ** 2)))
    out["corr table"] = pd.DataFrame(cr, index=["n", "r", "t"]).T
    return out
