def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allr = {h: [] for h in (1,3,5,10)}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; hi = b["high"].values; lo = b["low"].values; op = b["open"].values; v = b["volume"].values
            n = len(b)
            rng = pd.Series(hi - lo)
            mr = rng.shift(1).rolling(20).mean().values
            mv = pd.Series(v).shift(1).rolling(20).mean().values
            ph = pd.Series(hi).shift(1).rolling(20).max().values
            for h in (1,3,5,10):
                for i in range(0, n-h, h):
                    allr[h].append(c[i+h]/c[i]-1)
            for i in range(n):
                r = {"coin": coin, "win": w, "pos": i,
                     "ra": (b["regime_trend"].iat[i]=="rising") and (b["regime_agitation"].iat[i]=="agitated"),
                     "trend": b["regime_trend"].iat[i], "agit": b["regime_agitation"].iat[i],
                     "newhigh": (not np.isnan(ph[i])) and hi[i] > ph[i],
                     "wick": (hi[i]-max(op[i],c[i]))/mr[i] if mr[i] and not np.isnan(mr[i]) else np.nan,
                     "clpos": (c[i]-lo[i])/(hi[i]-lo[i]) if hi[i]>lo[i] else np.nan,
                     "vol": v[i]/mv[i] if mv[i] and not np.isnan(mv[i]) else np.nan,
                     "fc": b["forecast"].iat[i]}
                for h in (1,3,5,10):
                    r[f"r{h}"] = c[i+h]/c[i]-1 if i+h < n else np.nan
                rows.append(r)
        drift[coin] = {h: np.mean(allr[h]) for h in allr}
    df = pd.DataFrame(rows)
    for h in (1,3,5,10):
        df[f"u{h}"] = df[f"r{h}"] - df["coin"].map(lambda k: drift[k][h])
    df["prod"] = df["wick"]*df["vol"]
    out = {}
    out["drift"] = pd.DataFrame(drift).T
    ra = df[df.ra]
    out["counts"] = pd.Series({"bars": len(df), "ra_bars": len(ra), "ra_newhigh": int(ra.newhigh.sum()),
                               "all_newhigh": int(df.newhigh.sum())})
    def summ(g, h):
        x = g[f"u{h}"].dropna()
        return pd.Series({"n": len(x), "mean_u%": 100*x.mean(), "t": stats.ttest_1samp(x, 0).statistic if len(x)>2 else np.nan})
    # baseline: regime days vs new-high days, by horizon (overlapping, info)
    tab = []
    for h in (1,3,5,10):
        for name, g in [("ra_all", ra), ("ra_newhigh", ra[ra.newhigh]), ("ra_nonNH", ra[~ra.newhigh]),
                        ("other_regime_newhigh", df[(~df.ra) & df.newhigh])]:
            s = summ(g, h); s["h"] = h; s["grp"] = name; tab.append(s)
    out["base_overlap"] = pd.DataFrame(tab)
    nh = ra[ra.newhigh].copy()
    nh["prod_q"] = pd.qcut(nh["prod"].rank(method="first"), 3, labels=["lo","mid","hi"])
    nh["wick_q"] = pd.qcut(nh["wick"].rank(method="first"), 3, labels=["lo","mid","hi"])
    nh["cl_q"] = pd.qcut(nh["clpos"].rank(method="first"), 3, labels=["lowclose","mid","highclose"])
    nh["vol_q"] = pd.qcut(nh["vol"].rank(method="first"), 3, labels=["lo","mid","hi"])
    for q in ["prod_q","wick_q","cl_q","vol_q"]:
        out["nh_by_"+q] = nh.groupby(q, observed=True)[["u1","u3","u5","u10"]].agg(lambda x: round(100*x.mean(),3))
    out["nh_n_by_q"] = nh.groupby("prod_q", observed=True).size()
    # correlations
    cr = {}
    for h in (1,3,5,10):
        for f in ["prod","wick","vol","clpos"]:
            s = nh[[f, f"u{h}"]].dropna()
            rr, p = stats.spearmanr(s[f], s[f"u{h}"])
            cr[(f,h)] = rr
    out["spearman_nh"] = pd.Series(cr).unstack()
    out["nh_by_coin"] = nh.groupby("coin")[["u3","u10"]].agg(["count","mean"]).round(4)
    nh["year"] = 0
    out["nh_by_win"] = nh.groupby("win")["u3"].agg(["count","mean"]).round(4)
    return out
