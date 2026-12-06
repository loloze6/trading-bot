def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    allret = {}
    for coin, wins in bars.items():
        cr = []
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float)
            h = df["high"].astype(float); l = df["low"].astype(float); o = df["open"].astype(float)
            r1 = c.pct_change()
            feat = pd.DataFrame({
                "ret1": r1,
                "ret3": c/c.shift(3)-1,
                "ret5": c/c.shift(5)-1,
                "ret10": c/c.shift(10)-1,
                "ret20": c/c.shift(20)-1,
                "vol20": r1.rolling(20).std(),
                "dd20": c/c.rolling(20).max()-1,
                "up20": c/c.rolling(20).min()-1,
                "clv": (c-l)/(h-l).replace(0,np.nan),
                "rng": (h-l)/c,
                "fc": df["forecast"].astype(float),
                "alloc": df["postRebalance_current_allocation"].astype(float),
                "wd": pd.to_datetime(df["timestamp"]).dt.weekday,
            })
            feat["rng_rel"] = feat["rng"]/feat["vol20"]
            feat["dd20_v"] = feat["dd20"]/feat["vol20"]
            feat["ret5_v"] = feat["ret5"]/(feat["vol20"]*np.sqrt(5))
            feat["ret20_v"] = feat["ret20"]/(feat["vol20"]*np.sqrt(20))
            feat["ret1_v"] = feat["ret1"]/feat["vol20"]
            feat["inreg"] = (df["regime_trend"]=="rising")&(df["regime_agitation"]=="agitated")
            n = len(df)
            for p in range(0, n-5, 5):
                f5 = c.iloc[p+5]/c.iloc[p]-1
                cr.append(f5)
                d = feat.iloc[p].to_dict(); d.update(coin=coin, w=w, f5=f5)
                d["f2"] = c.iloc[min(p+2,n-1)]/c.iloc[p]-1
                rows.append(d)
        allret[coin] = np.mean(cr) if cr else np.nan
    X = pd.DataFrame(rows)
    X["ex5"] = X["f5"] - X["coin"].map(allret)
    R = X[X["inreg"]].copy()
    out = {}
    out["cases"] = pd.Series({"all": len(X), "inreg": len(R), "inreg_mean_ex5": R["ex5"].mean(),
                              "inreg_mean_f5": R["f5"].mean(), "t_ex5": stats.ttest_1samp(R["ex5"].dropna(),0).statistic})
    out["inreg_by_coin"] = R.groupby("coin")["ex5"].agg(["count","mean"])
    feats = ["ret1","ret3","ret5","ret10","ret20","vol20","dd20","up20","clv","rng","rng_rel","dd20_v","ret5_v","ret20_v","ret1_v","fc","alloc"]
    res = {}
    for f in feats:
        s = R[[f,"ex5","f2"]].replace([np.inf,-np.inf],np.nan).dropna()
        if len(s) < 30: continue
        rho, p = stats.spearmanr(s[f], s["ex5"])
        lr = stats.linregress(s[f], s["ex5"])
        q = pd.qcut(s[f].rank(method="first"), 3, labels=False)
        top = s["ex5"][q==2]; bot = s["ex5"][q==0]
        res[f] = dict(n=len(s), rho=rho, p=p, ols_t=lr.slope/lr.stderr, top=top.mean(), bot=bot.mean(),
                      welch_t=stats.ttest_ind(top,bot,equal_var=False).statistic,
                      rho2d=stats.spearmanr(s[f], s["f2"])[0])
    out["feature_grading_inreg"] = pd.DataFrame(res).T
    # same features over all regimes for contrast
    res2 = {}
    for f in ["ret1_v","ret5_v","ret20_v","dd20_v","clv","rng_rel","vol20"]:
        s = X[[f,"ex5"]].replace([np.inf,-np.inf],np.nan).dropna()
        rho, p = stats.spearmanr(s[f], s["ex5"]); res2[f]=dict(n=len(s),rho=rho,p=p)
    out["feature_grading_all"] = pd.DataFrame(res2).T
    out["inreg_by_weekday"] = R.groupby("wd")["ex5"].agg(["count","mean"])
    out["inreg_by_window"] = R.groupby("w")["ex5"].agg(["count","mean"])
    return out
