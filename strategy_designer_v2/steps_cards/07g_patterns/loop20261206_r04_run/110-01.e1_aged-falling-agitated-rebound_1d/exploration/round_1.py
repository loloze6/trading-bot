def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allret = {1: [], 3: [], 5: [], 10: []}
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].values; o = b["open"].values; h = b["high"].values; l = b["low"].values
            n = len(b)
            rng = pd.Series(h - l)
            mrng = rng.rolling(20, min_periods=10).mean().shift(1).values
            lowsh = (np.minimum(o, c) - l) / mrng
            upsh = (h - np.maximum(o, c)) / mrng
            clv = np.where(h > l, (c - l) / (h - l), np.nan)
            width = (h - l) / mrng
            r1 = pd.Series(c).pct_change().values
            sd = pd.Series(r1).rolling(20, min_periods=10).std().shift(1).values
            r1s = r1 / sd
            r5 = pd.Series(c).pct_change(5).values / (sd * np.sqrt(5))
            r20 = pd.Series(c).pct_change(20).values / (sd * np.sqrt(20))
            vol = b["volume"].values
            vrel = vol / pd.Series(vol).rolling(20, min_periods=10).mean().shift(1).values
            sdlev = sd / pd.Series(r1).rolling(60, min_periods=30).std().shift(1).values
            ts = pd.to_datetime(b["timestamp"])
            for H in allret:
                for i in range(0, n - H, H):
                    allret[H].append(c[i + H] / c[i] - 1)
            for i in range(0, n, 5):
                f = {}
                for H in (1, 3, 5, 10):
                    f["f%d" % H] = c[i + H] / c[i] - 1 if i + H < n else np.nan
                rows.append(dict(coin=coin, w=w, fa=(b["regime_trend"].iat[i] == "falling") and (b["regime_agitation"].iat[i] == "agitated"),
                                 trend=b["regime_trend"].iat[i], agit=b["regime_agitation"].iat[i],
                                 lowsh=lowsh[i], upsh=upsh[i], clv=clv[i], width=width[i], r1s=r1s[i], r5=r5[i], r20=r20[i],
                                 vrel=vrel[i], sdlev=sdlev[i], fc=b["forecast"].iat[i], wd=ts.iat[i].weekday(), yr=ts.iat[i].year, **f))
        drift[coin] = {H: np.mean(v) for H, v in allret.items()}
    df = pd.DataFrame(rows)
    for H in (1, 3, 5, 10):
        df["x%d" % H] = df["f%d" % H] - df["coin"].map(lambda k: drift[k][H])
    fa = df[df.fa].copy()
    out = {}
    out["counts"] = pd.Series({"all grid": len(df), "fa grid": len(fa), "fa x5 nonan": fa["x5"].notna().sum()})
    out["fa by coin"] = fa.groupby("coin")["x5"].agg(["count", "mean"])
    feats = ["lowsh", "upsh", "clv", "width", "r1s", "r5", "r20", "vrel", "sdlev", "fc"]
    res = []
    for ft in feats:
        for H in (1, 3, 5, 10):
            d = fa[[ft, "x%d" % H]].dropna()
            if len(d) < 30: continue
            sl = stats.linregress(d[ft], d["x%d" % H])
            rho = stats.spearmanr(d[ft], d["x%d" % H]).correlation
            res.append(dict(feat=ft, H=H, n=len(d), slope_t=sl.slope / sl.stderr, rho=rho))
    out["fa slopes"] = pd.DataFrame(res).set_index(["feat", "H"]).round(3)
    q = []
    for ft in feats:
        d = fa[[ft, "x5"]].dropna()
        d["q"] = pd.qcut(d[ft].rank(method="first"), 4, labels=False)
        g = d.groupby("q")["x5"].agg(["mean", "count"])
        q.append(pd.Series(g["mean"].values * 100, index=["q%d" % k for k in range(4)], name=ft))
    out["fa x5 % by quartile"] = pd.DataFrame(q).round(2)
    out["fa x5 by weekday"] = fa.groupby("wd")["x5"].agg(["count", "mean"]).round(4)
    out["fa x5 by year"] = fa.groupby("yr")["x5"].agg(["count", "mean"]).round(4)
    # all-regime comparison for lowsh
    res2 = []
    for (t, a), g in df.groupby(["trend", "agit"]):
        d = g[["lowsh", "x5"]].dropna()
        if len(d) < 30: continue
        sl = stats.linregress(d["lowsh"], d["x5"])
        res2.append(dict(trend=t, agit=a, n=len(d), meanx5=d["x5"].mean(), lowsh_t=sl.slope / sl.stderr))
    out["lowsh by regime"] = pd.DataFrame(res2).round(4)
    # book days
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; dd.append(d)
    D = pd.concat(dd)
    D = D[D.book_return.notna() & (D.book_return != 0)]
    out["book days nonzero"] = pd.Series({"n": len(D), "mean": D.book_return.mean(), "sd": D.book_return.std(),
                                          "top5pct share of sum": D.book_return.nlargest(max(1, len(D)//20)).sum() / D.book_return.sum()})
    return out
