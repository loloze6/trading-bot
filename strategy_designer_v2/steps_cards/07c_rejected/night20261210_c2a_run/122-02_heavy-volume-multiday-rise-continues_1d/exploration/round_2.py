def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    drift = {}
    for H in (3, 5, 10):
        for coin, wins in bars.items():
            rets = []
            for w, df in wins.items():
                c = df["close"].values
                for i in range(0, len(c) - H, H):
                    rets.append(c[i + H] / c[i] - 1)
            drift[(coin, H)] = np.mean(rets) if rets else np.nan
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values; o = df["open"].values; v = df["volume"].values.astype(float)
            n = len(c)
            vs = pd.Series(v)
            vr5 = np.log(vs.rolling(5).mean() / vs.shift(5).rolling(30).mean()).values
            vr1 = np.log(vs / vs.shift(1).rolling(30).mean()).values
            # up-day volume share over 5 days
            up = (pd.Series(c) > pd.Series(c).shift(1)).astype(float)
            upvol = (vs * up).rolling(5).sum() / vs.rolling(5).sum()
            r5 = pd.Series(c).pct_change(5).values
            r1 = pd.Series(c).pct_change(1).values
            for i in range(0, n, 5):
                rec = dict(coin=coin, w=w, trend=df["regime_trend"].iat[i], agit=df["regime_agitation"].iat[i],
                           vr5=vr5[i], vr1=vr1[i], upv=upvol.iat[i], r5=r5[i], r1=r1[i])
                for H in (3, 5, 10):
                    rec[f"x{H}"] = (c[i + H] / c[i] - 1 - drift[(coin, H)]) if i + H < n else np.nan
                rows.append(rec)
    d = pd.DataFrame(rows)
    out = {}
    def summ(g, col="x5"):
        x = g[col].dropna()
        return pd.Series({"n": len(x), "mean": x.mean(), "med": x.median(),
                          "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan})
    def slope(g, xcol, ycol="x5"):
        g = g.dropna(subset=[xcol, ycol])
        if len(g) < 10: return pd.Series({"n": len(g)})
        lr = stats.linregress(g[xcol], g[ycol]); rs = stats.spearmanr(g[xcol], g[ycol])
        return pd.Series({"n": len(g), "slope": lr.slope, "t": lr.slope / lr.stderr, "spearman": rs.correlation})
    ris = d[d.trend == "rising"]
    sit = ris[ris.r5 > 0].copy()
    tab = {}
    for agit in ["agitated", "calm", "unknown", "all"]:
        g = sit if agit == "all" else sit[sit.agit == agit]
        for xc in ["vr5", "vr1", "upv", "r5"]:
            for y in ["x3", "x5", "x10"]:
                s = slope(g, xc, y)
                tab[(agit, xc, y)] = s
    out["slopes_sit"] = pd.DataFrame(tab).T
    # rising all, r5 grading both signs
    out["rising_r5_slope_all"] = pd.DataFrame({a: slope(ris if a == "all" else ris[ris.agit == a], "r5") for a in ["all", "agitated", "calm", "unknown"]}).T
    sit2 = sit.dropna(subset=["vr5"])
    sit2 = sit2.assign(vd=pd.qcut(sit2.vr5, 10, labels=False))
    out["sit_vr5_decile_x5"] = sit2.groupby("vd").apply(summ)
    out["sit_vr5_decile_bounds"] = sit2.groupby("vd").vr5.agg(["min", "max"])
    # heavy (top 20%) vs middle (40-80%) in agitated
    top = sit2[sit2.vd >= 8]; mid = sit2[(sit2.vd >= 4) & (sit2.vd < 8)]
    out["top_vs_mid"] = pd.Series({"top_mean": top.x5.mean(), "mid_mean": mid.x5.mean(),
                                   "welch_t": stats.ttest_ind(top.x5.dropna(), mid.x5.dropna(), equal_var=False).statistic})
    # upvol share quintiles
    s3 = sit.dropna(subset=["upv"]); s3 = s3.assign(uq=pd.qcut(s3.upv.rank(method="first"), 4, labels=False))
    out["sit_upv_q_x5"] = s3.groupby("uq").apply(summ)
    # vr5 in rising, r5<=0
    dn = ris[ris.r5 <= 0].dropna(subset=["vr5"])
    out["rising_r5neg_vr5_slope"] = slope(dn, "vr5")
    # medians / outlier check in q3: share of mean from top 5 cases
    q = sit2[sit2.vd.isin([6, 7])].x5.dropna().sort_values()
    out["q67_mean_without_top5"] = pd.Series({"mean": q.mean(), "mean_wo_top5": q.iloc[:-5].mean(), "n": len(q)})
    return out
