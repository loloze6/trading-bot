def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            vol = r1.rolling(30, min_periods=15).std()
            r3p = c / c.shift(3) - 1
            r10p = c / c.shift(10) - 1
            rng = (b["high"] - b["low"]) / b["close"].shift(1)
            loc = (b["close"] - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
            for h in [1, 2, 3, 5]:
                b[f"f{h}"] = c.shift(-h) / c - 1
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "r1": r1, "z": r1 / vol, "r3p": r3p, "r10p": r10p, "rng": rng, "loc": loc,
                "fa": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
                "fc": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm"),
                "f1": b["f1"], "f2": b["f2"], "f3": b["f3"], "f5": b["f5"],
                "fc_val": b["forecast"]})
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    out = {}
    # coin mean daily return over all windows
    mu = D.groupby("coin")["f1"].mean()
    D["x1"] = D["f1"] - D["coin"].map(mu)

    def clslope(sub, x, y):
        sub = sub.dropna(subset=[x, y])
        if len(sub) < 20: return (np.nan, np.nan, len(sub))
        X = sub[x].values; Y = sub[y].values
        Xc = np.column_stack([np.ones(len(X)), X])
        beta = np.linalg.lstsq(Xc, Y, rcond=None)[0]
        e = Y - Xc @ beta
        XtXi = np.linalg.inv(Xc.T @ Xc)
        g = pd.DataFrame(Xc * e[:, None]).groupby(sub["day"].values).sum().values
        V = XtXi @ (g.T @ g) @ XtXi
        return (beta[1], beta[1] / np.sqrt(V[1, 1]), len(sub))

    res = {}
    for name, m in [("FA all", D.fa), ("FA down", D.fa & (D.r1 < 0)), ("FA up", D.fa & (D.r1 > 0)),
                    ("FC all", D.fc), ("FC down", D.fc & (D.r1 < 0)), ("all", D.r1.notna()),
                    ("all down", D.r1 < 0)]:
        for x in ["r1", "z"]:
            s, t, n = clslope(D[m], x, "x1")
            res[(name, x)] = {"slope": s, "t": t, "n": n}
    out["slope next-day excess on day return"] = pd.DataFrame(res).T

    fa = D[D.fa & D.r1.notna()].copy()
    fa["q"] = pd.qcut(fa["r1"], 6, labels=False)
    g = fa.groupby("q").agg(n=("x1", "size"), r1_mean=("r1", "mean"), next_ex=("x1", "mean"),
                           next_sd=("x1", "std"), up_share=("f1", lambda s: (s > 0).mean()))
    g["t"] = g.next_ex / (g.next_sd / np.sqrt(g.n))
    out["FA sextiles of day return -> next-day excess"] = g

    # horizons, non-overlapping grid per window
    hz = {}
    for h in [1, 2, 3, 5]:
        sub = D[D.fa & (D.pos % h == 0)].copy()
        muh = D[D.pos % h == 0].groupby("coin")[f"f{h}"].mean()
        sub["xh"] = sub[f"f{h}"] - sub["coin"].map(muh)
        for x in ["r1", "r3p", "r10p", "z"]:
            dd = sub[sub[x] < 0] if x != "z" else sub[sub["r1"] < 0]
            s, t, n = clslope(dd, x, "xh")
            hz[(h, x)] = {"slope": s, "t": t, "n": n, "mean_ex": dd["xh"].mean()}
    out["FA down cases: horizon x situation"] = pd.DataFrame(hz).T

    fd = D[D.fa & (D.r1 < 0)]
    bc = {}
    for c_, s in fd.groupby("coin"):
        sl, t, n = clslope(s, "r1", "x1")
        bc[c_] = {"slope": sl, "t": t, "n": n, "mean_ex": s.x1.mean()}
    out["FA down by coin"] = pd.DataFrame(bc).T
    by = {}
    for y, s in fd.groupby("year"):
        sl, t, n = clslope(s, "r1", "x1")
        by[y] = {"slope": sl, "t": t, "n": n, "mean_ex": s.x1.mean()}
    out["FA down by year"] = pd.DataFrame(by).T
    # close location / range on FA down days
    fd2 = fd.dropna(subset=["loc", "x1"]).copy()
    fd2["lq"] = pd.qcut(fd2["loc"], 4, labels=False)
    out["FA down by close location quartile"] = fd2.groupby("lq").agg(n=("x1", "size"), loc=("loc", "mean"), next_ex=("x1", "mean"), sd=("x1", "std"))
    fd3 = fd.dropna(subset=["r10p", "x1"]).copy()
    fd3["q"] = pd.qcut(fd3["r10p"], 4, labels=False)
    out["FA down by 10d return quartile"] = fd3.groupby("q").agg(n=("x1", "size"), r10=("r10p", "mean"), next_ex=("x1", "mean"), sd=("x1", "std"))
    out["coin mean daily"] = mu
    return out
