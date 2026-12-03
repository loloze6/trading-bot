def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        # coin's mean h-bar return over all windows, non-overlapping grid
        for h in (1, 3, 5, 10):
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r1 = c.pct_change()
            sd = r1.rolling(30).std()
            ret3 = c / c.shift(3) - 1
            sc = ret3 / (sd * np.sqrt(3))
            ra = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            n = len(b)
            for i in range(n):
                d = dict(coin=coin, win=w, pos=i, sc=sc.iloc[i], ra=bool(ra.iloc[i]),
                         fc=b["forecast"].iloc[i], year=pd.Timestamp(b["timestamp"].iloc[i]).year)
                for h in (1, 3, 5, 10):
                    if i + h < n:
                        d[f"f{h}"] = c.iloc[i + h] / c.iloc[i] - 1 - drift[(coin, h)]
                    else:
                        d[f"f{h}"] = np.nan
                rows.append(d)
    df = pd.DataFrame(rows).dropna(subset=["sc"])
    out = {}
    ra = df[df.ra]
    out["n_ra_bars_by_coin"] = ra.groupby("coin").size()
    # bins by scaled 3d return, per horizon on its grid
    bins = [-np.inf, -1, -0.3, 0.3, 1, 1.5, np.inf]
    res = []
    for h in (1, 3, 5, 10):
        g = ra[ra.pos % h == 0].dropna(subset=[f"f{h}"]).copy()
        g["bin"] = pd.cut(g.sc, bins)
        for k, gg in g.groupby("bin", observed=True):
            x = gg[f"f{h}"]
            res.append(dict(h=h, bin=str(k), n=len(x), mean=x.mean(),
                            t=x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan))
        x = g[f"f{h}"]; s = g.sc
        res.append(dict(h=h, bin="slope_all", n=len(x), mean=stats.linregress(s, x).slope,
                        t=stats.linregress(s, x).slope / stats.linregress(s, x).stderr))
        p = g[g.sc > 0]
        lr = stats.linregress(p.sc, p[f"f{h}"])
        res.append(dict(h=h, bin="slope_pos", n=len(p), mean=lr.slope, t=lr.slope / lr.stderr))
    out["ra_by_bin_horizon"] = pd.DataFrame(res)
    # by coin, h=3, sc>0
    g = ra[(ra.pos % 3 == 0) & (ra.sc > 0)].dropna(subset=["f3"])
    out["ra_pos_h3_by_coin"] = g.groupby("coin")["f3"].agg(["count", "mean"])
    out["ra_pos_h3_by_year"] = g.groupby("year")["f3"].agg(["count", "mean"])
    g10 = ra[(ra.pos % 10 == 0)].dropna(subset=["f10"])
    out["ra_h10_by_coin_pos_vs_neg"] = g10.groupby(["coin", g10.sc > 0])["f10"].agg(["count", "mean"])
    # comparison: all regimes
    al = df[(df.pos % 3 == 0)].dropna(subset=["f3"]).copy()
    al["bin"] = pd.cut(al.sc, bins)
    out["all_regimes_h3_by_bin"] = al.groupby(["ra", "bin"], observed=True)["f3"].agg(["count", "mean"])
    return out
