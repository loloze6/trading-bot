def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float)
            rng = (h - l).rolling(30).mean()
            chg = c.diff()
            sf = (-chg).clip(lower=0) / rng
            sr = chg.clip(lower=0) / rng
            s3 = (-(c - c.shift(3))).clip(lower=0) / rng
            ret1 = c.pct_change()
            vol30 = ret1.rolling(30).std()
            ret20 = c / c.shift(20) - 1
            inreg = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            year = pd.to_datetime(b["timestamp"]).dt.year
            n = len(b)
            for H in [1, 2, 3, 5, 10]:
                fwd = c.shift(-H) / c - 1
                for i in range(0, n, H):
                    if i + H >= n: continue
                    rows.append(dict(coin=coin, w=w, H=H, year=year[i], inreg=bool(inreg[i]),
                                     sf=sf[i], sr=sr[i], s3=s3[i], fwd=fwd[i], ret20=ret20[i],
                                     closepos=(c[i]-l[i])/(h[i]-l[i]) if h[i]>l[i] else np.nan,
                                     day=str(b["timestamp"][i])[:10]))
    df = pd.DataFrame(rows)
    drift = df.groupby(["coin", "H"])["fwd"].mean().rename("drift")
    df = df.join(drift, on=["coin", "H"])
    df["ex"] = df["fwd"] - df["drift"]

    def summ(g):
        return pd.Series(dict(n=len(g), mean_fwd=g["fwd"].mean(), mean_ex=g["ex"].mean(),
                              t_ex=stats.ttest_1samp(g["ex"].dropna(), 0).statistic if len(g) > 2 else np.nan))

    r = df[df.inreg].dropna(subset=["sf", "fwd"]).copy()
    # bucket by scaled fall
    r["fb"] = pd.cut(r["sf"], [-0.01, 0.0001, 0.3, 0.6, 1.0, 1.5, 100], labels=["up/flat", "0-.3", ".3-.6", ".6-1", "1-1.5", ">1.5"])
    out["inreg by fall bucket x H (mean_ex)"] = r.groupby(["fb", "H"])["ex"].mean().unstack()
    out["inreg by fall bucket x H (n)"] = r.groupby(["fb", "H"])["ex"].size().unstack()
    out["inreg by fall bucket x H (t)"] = r.groupby(["fb", "H"])["ex"].apply(lambda x: stats.ttest_1samp(x, 0).statistic if len(x) > 2 else np.nan).unstack()
    # rises
    r["rb"] = pd.cut(r["sr"], [-0.01, 0.0001, 0.5, 1.0, 100], labels=["down/flat", "0-.5", ".5-1", ">1"])
    out["inreg by rise bucket x H (mean_ex)"] = r.groupby(["rb", "H"])["ex"].mean().unstack()
    # 3-day scaled fall
    r["f3"] = pd.cut(r["s3"], [-0.01, 0.0001, 1, 2, 3, 100], labels=["0", "0-1", "1-2", "2-3", ">3"])
    out["inreg by 3d fall x H (mean_ex)"] = r.groupby(["f3", "H"])["ex"].mean().unstack()
    out["inreg by 3d fall x H (n)"] = r.groupby(["f3", "H"])["ex"].size().unstack()
    # correlations
    cr = []
    for H in [1, 2, 3, 5, 10]:
        g = r[r.H == H]
        for v in ["sf", "sr", "s3", "closepos", "ret20"]:
            gg = g.dropna(subset=[v])
            rr, p = stats.pearsonr(gg[v], gg["ex"])
            cr.append(dict(H=H, var=v, corr=rr, n=len(gg), t=rr*np.sqrt((len(gg)-2)/(1-rr**2))))
    out["inreg corr of ex with vars"] = pd.DataFrame(cr).pivot(index="var", columns="H", values="t")
    # outside regime, for comparison
    o = df[~df.inreg].dropna(subset=["sf", "fwd"]).copy()
    o["fb"] = pd.cut(o["sf"], [-0.01, 0.0001, 0.3, 0.6, 1.0, 1.5, 100], labels=["up/flat", "0-.3", ".3-.6", ".6-1", "1-1.5", ">1.5"])
    out["outside by fall bucket x H (mean_ex)"] = o.groupby(["fb", "H"])["ex"].mean().unstack()
    # by coin, H=2, big falls >0.6
    g2 = r[(r.H == 2)]
    g2 = g2.assign(big=g2.sf > 0.6)
    out["inreg H2 by coin x big fall mean_ex"] = g2.groupby(["coin", "big"])["ex"].mean().unstack()
    out["inreg H2 by year x big fall mean_ex"] = g2.groupby(["year", "big"])["ex"].mean().unstack()
    out["inreg H2 by year counts"] = g2.groupby(["year", "big"])["ex"].size().unstack()
    # close position on down days, H=3
    g3 = r[(r.H == 3) & (r.sf > 0)].dropna(subset=["closepos"])
    g3 = g3.assign(cp=pd.cut(g3.closepos, [-0.01, 0.25, 0.5, 0.75, 1.01]))
    out["inreg down days H3 by close position"] = g3.groupby("cp")["ex"].agg(["size", "mean"])
    out["inreg overall mean fwd by H"] = r.groupby("H")[["fwd", "ex"]].mean()
    return out
