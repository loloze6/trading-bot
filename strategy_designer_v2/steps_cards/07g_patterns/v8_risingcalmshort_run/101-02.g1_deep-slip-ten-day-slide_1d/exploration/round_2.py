def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd30 = r1.rolling(30).std()
            for L in [10, 20, 40, 60]:
                b[f"slip{L}"] = (c / c.rolling(L).max() - 1) / sd30
            b["ret20"] = (c / c.shift(20) - 1) / (sd30 * np.sqrt(20))
            b["r1z"] = r1 / sd30
            b["age"] = c.rolling(20).apply(lambda a: len(a) - 1 - np.argmax(a), raw=True)
            for h in [3, 5, 10, 20]:
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["alloc"] = b["postRebalance_current_allocation"].astype(float)
            v = b["postRebalance_total_value"].astype(float)
            b["bret"] = v.shift(-1) / v - 1  # value change over next bar
            b["g1"] = b["alloc"] * (c.shift(-1) / c - 1)
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    rc = df[df["rc"]].copy()
    # drifts per horizon on own grid
    res = {}
    for h in [3, 5, 10, 20]:
        gh = df[df["pos"] % h == 0].dropna(subset=[f"f{h}"])
        dr = gh.groupby("coin")[f"f{h}"].mean()
        df[f"x{h}"] = df[f"f{h}"] - df["coin"].map(dr)
        g = df[(df["pos"] % h == 0) & df["rc"]].dropna(subset=[f"x{h}", "slip20"])
        rho, p = stats.spearmanr(g["slip20"], g[f"x{h}"])
        q = pd.qcut(g["slip20"], 3, labels=False)
        m = g.groupby(q)[f"x{h}"].agg(["count", "mean"])
        res[h] = {"n": len(g), "spearman": rho, "p": p, "deep tercile mean": m["mean"].iloc[0],
                  "mid": m["mean"].iloc[1], "shallow": m["mean"].iloc[2]}
    out["horizon: slip20 vs excess (grid)"] = pd.DataFrame(res).T
    g = df[(df["pos"] % 10 == 0) & df["rc"]].dropna(subset=["x10"])
    res = {}
    for f in ["slip10", "slip20", "slip40", "slip60", "age", "ret20", "r1z"]:
        d = g.dropna(subset=[f])
        rho, p = stats.spearmanr(d[f], d["x10"])
        sl = stats.linregress(d[f], d["x10"])
        res[f] = {"n": len(d), "spearman": rho, "p": p, "ols_t": sl.slope / sl.stderr}
    out["lookback variants vs x10 (grid)"] = pd.DataFrame(res).T
    # deep slip tercile: by coin and window group
    d = g.dropna(subset=["slip20"]).copy()
    d["terc"] = pd.qcut(d["slip20"], 3, labels=["deep", "mid", "shallow"])
    out["x10 by coin x tercile (mean)"] = d.pivot_table(index="coin", columns="terc", values="x10", aggfunc="mean")
    out["count by coin x tercile"] = d.pivot_table(index="coin", columns="terc", values="x10", aggfunc="count")
    d["wn"] = d["win"].str[1:].astype(int)
    d["half"] = np.where(d["wn"] <= 12, "w1-w12", "w13-w18")
    out["x10 by half x tercile"] = d.pivot_table(index="half", columns="terc", values="x10", aggfunc=["mean", "count"])
    # book gain by slip tercile, all rc bars
    r = df[df["rc"]].dropna(subset=["slip20", "g1"]).copy()
    r["terc"] = pd.qcut(r["slip20"], 3, labels=["deep", "mid", "shallow"])
    t = r.groupby("terc")["g1"].agg(["count", "mean", "sum"])
    t["alloc_mean"] = r.groupby("terc")["alloc"].mean()
    t["slip_mean"] = r.groupby("terc")["slip20"].mean()
    out["book bar gain by slip tercile (all rc bars)"] = t
    # next-1-day coin return after rc bars by slip tercile (overlap, info)
    r["f1"] = r["f3"]
    t = r.groupby("terc")["x10"].agg(["count", "mean"]) if "x10" in r else None
    r2 = df[df["rc"]].dropna(subset=["slip20", "x10"]).copy()
    r2["terc"] = pd.qcut(r2["slip20"], 3, labels=["deep", "mid", "shallow"])
    out["overlap x10 by tercile"] = r2.groupby("terc")["x10"].agg(["count", "mean", "std"])
    # deep-slip continuous fit within deep half only
    dd = g.dropna(subset=["slip20"])
    dd = dd[dd["slip20"] < dd["slip20"].median()]
    sl = stats.linregress(dd["slip20"], dd["x10"])
    out["within deeper half: slope, t, n"] = pd.Series({"slope": sl.slope, "t": sl.slope / sl.stderr, "n": len(dd)})
    return out
