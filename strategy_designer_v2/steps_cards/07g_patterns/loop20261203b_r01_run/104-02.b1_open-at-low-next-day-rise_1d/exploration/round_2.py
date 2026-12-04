def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c, o, hi, lo = b["close"], b["open"], b["high"], b["low"]
            rng = (hi - lo).replace(0, np.nan)
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b))})
            d["ret1"] = c / c.shift(1) - 1
            d["vol20"] = d["ret1"].rolling(20, min_periods=10).std()
            d["zret"] = d["ret1"] / d["vol20"]
            d["openshare"] = (o - lo) / rng
            d["cloc"] = (c - lo) / rng
            d["body"] = (c - o) / rng
            d["rngz"] = (hi - lo) / c / d["vol20"]
            d["dipz"] = (o - lo) / c / d["vol20"]
            d["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            d["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            d["yr"] = d["day"].dt.year
            for h in (1, 2, 3):
                d[f"f{h}"] = c.shift(-h) / c - 1
            d["reg"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            d["alloc"] = b["postRebalance_current_allocation"]
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    for h in (1, 2, 3):
        g = D[D["pos"] % h == 0]
        mu = g.groupby("coin")[f"f{h}"].mean()
        D.loc[g.index, f"x{h}"] = g[f"f{h}"] - g["coin"].map(mu)
    R = D[D["reg"]].copy()
    out = {}
    def clus_t(s, f, y):
        s = s[[f, y, "day"]].dropna()
        X = s[f] - s[f].mean()
        b = (X * s[y]).sum() / (X ** 2).sum()
        e = s[y] - s[y].mean() - b * X
        g = (X * e).groupby(s["day"]).sum()
        se = np.sqrt((g ** 2).sum()) / (X ** 2).sum()
        return b, b / se, len(s), s["day"].nunique()
    tab = []
    for nm, S in (("all", R), ("up", R[R.ret1 > 0]), ("down", R[R.ret1 <= 0])):
        for f in ("zret", "cloc", "openshare", "dipz", "rngz", "body"):
            for h in (1, 2, 3):
                b, t, n, nd = clus_t(S, f, f"x{h}")
                tab.append({"set": nm, "feat": f, "h": h, "slope%": b * 100, "t_clus": t, "n": n, "days": nd})
    out["clustered slopes"] = pd.DataFrame(tab).round(3)
    # multivariate on up days: openshare vs cloc vs zret (h1)
    mv = []
    for nm, S in (("up", R[R.ret1 > 0]), ("down", R[R.ret1 <= 0]), ("all", R)):
        s = S[["openshare", "cloc", "zret", "rngz", "x1"]].dropna()
        X = np.column_stack([np.ones(len(s)), s[["openshare", "cloc", "zret", "rngz"]].values])
        beta, *_ = np.linalg.lstsq(X, s["x1"].values, rcond=None)
        e = s["x1"].values - X @ beta
        cov = np.linalg.inv(X.T @ X) * (e @ e) / (len(s) - X.shape[1])
        mv.append(dict(set=nm, n=len(s), **{f"t_{k}": beta[i + 1] / np.sqrt(cov[i + 1, i + 1]) for i, k in enumerate(["openshare", "cloc", "zret", "rngz"])}))
    out["multivar t (h1)"] = pd.DataFrame(mv).round(2)
    # down-day size rebound by year and by window halves
    dn = R[R.ret1 <= 0]
    yy = []
    for y, S in dn.groupby("yr"):
        s = S[["zret", "x1"]].dropna()
        if len(s) > 15:
            sl = stats.linregress(s["zret"], s["x1"]); yy.append({"yr": y, "n": len(s), "slope%": sl.slope * 100, "t": sl.slope / sl.stderr})
    out["down zret->x1 by year"] = pd.DataFrame(yy).round(3)
    yy = []
    for cn, S in dn.groupby("coin"):
        s = S[["zret", "x1"]].dropna()
        if len(s) > 15:
            sl = stats.linregress(s["zret"], s["x1"]); yy.append({"coin": cn, "n": len(s), "slope%": sl.slope * 100, "t": sl.slope / sl.stderr})
    out["down zret->x1 by coin"] = pd.DataFrame(yy).round(3)
    q = pd.qcut(dn["zret"], 5, labels=False)
    out["down zret quintiles x1 x2 %"] = dn.groupby(q)[["zret", "x1", "x2"]].mean().assign(x1=lambda t: t.x1 * 100, x2=lambda t: t.x2 * 100, n=dn.groupby(q).size()).round(3)
    # cloc*zret 2x2 for all days
    R["lowc"] = R.cloc < R.cloc.median(); R["bigdn"] = R.zret < R.zret.median()
    out["low close x big down x1 %"] = R.groupby(["lowc", "bigdn"])["x1"].agg(["mean", "count"]).assign(mean=lambda t: t["mean"] * 100).round(3)
    # tuesday by year
    out["weekday1 x1 by year %"] = R[R.wd == 1].groupby("yr")["x1"].agg(["mean", "count"]).assign(mean=lambda t: t["mean"] * 100).round(3)
    # book on its positioned up days vs not
    P = R[R.alloc.abs() > 0]
    out["book: mean x1 when in position vs not %"] = pd.Series({"in": R[R.alloc > 0]["x1"].mean() * 100, "n_in": (R.alloc > 0).sum(), "out": R[R.alloc <= 0]["x1"].mean() * 100, "n_out": (R.alloc <= 0).sum()}).round(3)
    return out
