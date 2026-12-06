def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            h = b["high"].astype(float).values
            l = b["low"].astype(float).values
            n = len(b)
            r1 = np.full(n, np.nan); r1[1:] = c[1:]/c[:-1]-1
            r2 = np.full(n, np.nan); r2[2:] = c[2:]/c[:-2]-1
            vol = pd.Series(r1).rolling(60, min_periods=20).std().values
            rng = h-l; cl = np.where(rng>0, (c-l)/rng, np.nan)
            for i in range(n):
                d = {"coin":coin, "win":w, "pos":i, "r1":r1[i], "r2":r2[i], "vol":vol[i], "cl":cl[i],
                     "fa": (b.loc[i,"regime_trend"]=="falling") and (b.loc[i,"regime_agitation"]=="agitated"),
                     "day": pd.Timestamp(b.loc[i,"timestamp"]).normalize(),
                     "year": pd.Timestamp(b.loc[i,"timestamp"]).year,
                     "alloc": float(b.loc[i,"postRebalance_current_allocation"])}
                for H in (1,2,3,5):
                    d[f"f{H}"] = c[i+H]/c[i]-1 if i+H < n else np.nan
                d["g1"] = c[i+2]/c[i+1]-1 if i+2 < n else np.nan   # day after next
                d["g23"] = c[i+3]/c[i+1]-1 if i+3 < n else np.nan  # days 2-3
                rows.append(d)
    df = pd.DataFrame(rows)
    for H in (1,2,3,5):
        m = df[df.pos % H == 0].groupby("coin")[f"f{H}"].mean()
        df[f"x{H}"] = df[f"f{H}"] - df.coin.map(m)
    m1 = df.groupby("coin")["f1"].mean(); m2 = df[df.pos%2==0].groupby("coin")["f2"].mean()
    df["xg1"] = df.g1 - df.coin.map(m1); df["xg23"] = df.g23 - df.coin.map(m2)
    fa = df[df.fa & df.r1.notna() & df.vol.notna()].copy()
    fa["z"] = fa.r1/fa.vol
    out = {}
    dn = fa[fa.r1 < 0].copy()
    dn["fz"] = -dn.z
    dn["q"] = pd.qcut(dn.fz, 4, labels=False)
    def clus(g, col):
        s = g.dropna(subset=[col]).groupby("day")[col].sum()
        k = g[col].notna().sum()
        if len(s) < 3: return pd.Series({"mean%":np.nan,"t_day":np.nan,"n":k,"days":len(s)})
        return pd.Series({"mean%":g[col].mean()*100, "t_day":s.mean()/(s.std(ddof=1)/np.sqrt(len(s))), "n":k, "days":len(s)})
    out["down-day quartile of fall size (3=largest): x1 clustered"] = dn.groupby("q").apply(lambda g: clus(g,"x1"))
    out["down-day quartile: day2 only (xg1), days2-3 (xg23)"] = pd.DataFrame({
        "xg1%": dn.groupby("q").xg1.mean()*100, "xg23%": dn.groupby("q").xg23.mean()*100,
        "x3%": dn[dn.pos%3==0].groupby("q").x3.mean()*100,
        "t_x3": dn[dn.pos%3==0].groupby("q").x3.apply(lambda s: stats.ttest_1samp(s.dropna(),0).statistic),
        "fz_mean": dn.groupby("q").fz.mean(), "r1_mean%": dn.groupby("q").r1.mean()*100})
    top = dn[dn.q == 3]
    out["largest-fall quartile by coin x1"] = top.groupby("coin").apply(lambda g: clus(g,"x1"))
    out["largest-fall quartile by year x1"] = top.groupby("year").apply(lambda g: clus(g,"x1"))
    out["largest-fall quartile by window x1 mean%"] = top.groupby("win").x1.agg(["mean","count"])
    # graded: weighted by fall size (as the plan) clustered
    dn["wx"] = dn.fz * dn.x1
    s = dn.dropna(subset=["wx"]).groupby("day").wx.sum()
    out["fz-weighted x1 per day t (explore half)"] = pd.Series({"t": s.mean()/(s.std(ddof=1)/np.sqrt(len(s))), "days": len(s)})
    out["spearman fz vs x1, xg1, x2 (down days)"] = pd.Series({k: stats.spearmanr(dn.fz, dn[k], nan_policy="omit")[0] for k in ("x1","xg1","x2")})
    # 2-day fall
    d2 = fa[fa.r2.notna() & (fa.r2 < 0)].copy(); d2["fz2"] = -d2.r2/(d2.vol*np.sqrt(2))
    d2["q"] = pd.qcut(d2.fz2, 4, labels=False)
    out["2-day fall quartile x1, x2"] = pd.DataFrame({"x1%": d2.groupby("q").x1.mean()*100,
        "t1": d2.groupby("q").apply(lambda g: clus(g,"x1")["t_day"]),
        "x2%": d2[d2.pos%2==0].groupby("q").x2.mean()*100})
    # close location within largest falls
    top = top.copy(); top["clh"] = top.cl < top.cl.median()
    out["largest falls: low close vs high close x1,x3"] = pd.DataFrame({"x1%": top.groupby("clh").x1.mean()*100,
        "x3%": top.groupby("clh").x3.mean()*100, "n": top.groupby("clh").size()})
    # book: was the position actually held on the large-fall days?
    out["alloc mean by quartile"] = dn.groupby("q").alloc.mean()
    return out
