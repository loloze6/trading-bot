def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    allrows = []
    for off in range(5):
        rows = []
        allret = {}
        for coin, wins in bars.items():
            cr = []
            for w, df in wins.items():
                df = df.reset_index(drop=True)
                c = df["close"].astype(float); h = df["high"].astype(float); l = df["low"].astype(float)
                r1 = c.pct_change()
                vol20 = r1.rolling(20).std()
                rng = (h-l)/c
                feat = pd.DataFrame({
                    "ret3": c/c.shift(3)-1,
                    "ret2": c/c.shift(2)-1,
                    "ret3_v": (c/c.shift(3)-1)/(vol20*np.sqrt(3)),
                    "rng": rng,
                    "rng_vs20": rng/rng.rolling(20).mean(),
                    "rng3": ((h.rolling(3).max()-l.rolling(3).min())/c),
                    "vol20": vol20,
                    "fc": df["forecast"].astype(float),
                })
                feat["inreg"] = (df["regime_trend"]=="rising")&(df["regime_agitation"]=="agitated")
                n = len(df)
                # grid always from 0 for coin mean; offset grid for cases
                for p in range(0, n-5, 5):
                    cr.append(c.iloc[p+5]/c.iloc[p]-1)
                for p in range(off, n-5, 5):
                    d = feat.iloc[p].to_dict(); d.update(coin=coin, w=w, f5=c.iloc[p+5]/c.iloc[p]-1, off=off)
                    rows.append(d)
            allret[coin] = np.mean(cr)
        X = pd.DataFrame(rows); X["ex5"] = X["f5"]-X["coin"].map(allret)
        allrows.append(X)
    A = pd.concat(allrows)
    R = A[A["inreg"]]
    res = {}
    for f in ["ret3","ret2","ret3_v","rng","rng_vs20","rng3","vol20","fc"]:
        for off in range(5):
            s = R[R["off"]==off][[f,"ex5"]].replace([np.inf,-np.inf],np.nan).dropna()
            rho, p = stats.spearmanr(s[f], s["ex5"])
            res[(f,off)] = dict(n=len(s), rho=rho, p=p)
    out["rho_by_grid_offset"] = pd.DataFrame(res).T
    # per coin and by early/late windows for ret3 and rng, offset 0
    R0 = R[R["off"]==0].copy()
    R0["wn"] = R0["w"].str[1:].astype(int)
    R0["half"] = np.where(R0["wn"]<=14, "w<=14", "w>14")
    g = {}
    for f in ["ret3","rng"]:
        for key, sub in list(R0.groupby("coin"))+list(R0.groupby("half")):
            s = sub[[f,"ex5"]].dropna()
            if len(s)>=10:
                g[(f,key)] = dict(n=len(s), rho=stats.spearmanr(s[f],s["ex5"])[0])
    out["subgroups"] = pd.DataFrame(g).T
    # tercile means of ret3 pooled over offsets (overlapping across offsets: descriptive)
    for f in ["ret3","rng"]:
        s = R0[[f,"ex5","f5"]].dropna()
        s["q"] = pd.qcut(s[f].rank(method="first"),3,labels=["low","mid","high"])
        out["terciles_"+f] = s.groupby("q")[["ex5","f5"]].agg(["count","mean"])
    # partial: ret3 controlling for rng (OLS both)
    s = R0[["ret3","rng","vol20","ex5"]].dropna()
    Xm = np.column_stack([np.ones(len(s)), s["ret3"], s["rng"], s["vol20"]])
    b, *_ = np.linalg.lstsq(Xm, s["ex5"], rcond=None)
    resid = s["ex5"]-Xm@b
    sig2 = (resid**2).sum()/(len(s)-4)
    se = np.sqrt(np.diag(sig2*np.linalg.inv(Xm.T@Xm)))
    out["ols_ret3_rng_vol20"] = pd.DataFrame({"coef":b,"t":b/se}, index=["const","ret3","rng","vol20"])
    # book: daily returns in regime vs not
    dd = []
    for coin, wins in data["days"].items():
        for w, df in wins.items():
            b2 = bars[coin][w]
            b2 = b2.assign(day=pd.to_datetime(b2["timestamp"]).dt.floor("D"))
            last = b2.groupby("day").last()
            inreg = ((last["regime_trend"]=="rising")&(last["regime_agitation"]=="agitated")).shift(1)
            d = df.set_index(pd.to_datetime(df["day"]).dt.floor("D"))
            d["inreg"] = inreg.reindex(d.index)
            dd.append(d.assign(coin=coin))
    D = pd.concat(dd)
    Dr = D[D["inreg"]==True]
    out["book_inreg"] = pd.Series({"days":len(Dr),"book_mean":Dr["book_return"].mean(),
        "coin_mean":Dr["coin_return"].mean(),"book_t":stats.ttest_1samp(Dr["book_return"].dropna(),0).statistic})
    return out
