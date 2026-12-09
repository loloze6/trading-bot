def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            n = len(df)
            age = df.get("debug_info.components.fall_age.last_history_value")
            for h in (5, 10, 20):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, win=w, h=h, i=i,
                                     ret=c[i+h]/c[i]-1,
                                     trend=df["regime_trend"].iat[i],
                                     agit=df["regime_agitation"].iat[i],
                                     age=(age.iat[i] if age is not None else np.nan),
                                     fc=df["forecast"].iat[i],
                                     ret20past=(c[i]/c[i-20]-1 if i>=20 else np.nan),
                                     year=pd.Timestamp(df["timestamp"].iat[i]).year))
    g = pd.DataFrame(rows)
    g["mean_h"] = g.groupby(["coin","h"])["ret"].transform("mean")
    g["ex"] = g["ret"] - g["mean_h"]
    f = g[g.trend == "falling"].copy()
    f["agedays"] = -f["age"]
    out = {}
    def summ(x):
        return pd.Series(dict(n=len(x), mean_ex=x.ex.mean(), mean_ret=x.ret.mean(),
                              t=(x.ex.mean()/(x.ex.std()/np.sqrt(len(x))) if len(x)>2 else np.nan)))
    # slope t by horizon: ex on age days
    res = {}
    for h in (5,10,20):
        x = f[(f.h==h)].dropna(subset=["agedays"])
        r = stats.linregress(x.agedays, x.ex)
        res[h] = dict(n=len(x), slope_per100d=r.slope*100, t=r.slope/r.stderr, mean_ex=x.ex.mean())
    out["slope by horizon (ex on age days)"] = pd.DataFrame(res).T
    f10 = f[f.h==10].dropna(subset=["agedays"]).copy()
    f10["ageb"] = pd.cut(f10.agedays, [0,40,60,90,120,180,250,400])
    out["10d by age bucket"] = f10.groupby("ageb").apply(summ)
    f20 = f[f.h==20].dropna(subset=["agedays"]).copy()
    f20["ageb"] = pd.cut(f20.agedays, [0,40,60,90,120,180,250,400])
    out["20d by age bucket"] = f20.groupby("ageb").apply(summ)
    out["10d by coin"] = f10.groupby("coin").apply(lambda x: pd.Series(dict(n=len(x), mean_ex=x.ex.mean(),
        corr=np.corrcoef(x.agedays,x.ex)[0,1] if len(x)>3 else np.nan, mean_age=x.agedays.mean())))
    out["10d by year"] = f10.groupby("year").apply(lambda x: pd.Series(dict(n=len(x), mean_ex=x.ex.mean(),
        corr=np.corrcoef(x.agedays,x.ex)[0,1] if len(x)>3 else np.nan, mean_age=x.agedays.mean())))
    out["10d by agitation"] = f10.groupby("agit").apply(lambda x: pd.Series(dict(n=len(x), mean_ex=x.ex.mean(),
        corr=np.corrcoef(x.agedays,x.ex)[0,1] if len(x)>3 else np.nan,
        t_slope=(lambda r: r.slope/r.stderr)(stats.linregress(x.agedays,x.ex)) if len(x)>3 else np.nan)))
    # rebound giveback: past 20d return sign by age young/old
    f10["young"] = f10.agedays < 60
    f10["pastup"] = f10.ret20past > 0
    out["10d young x past20 sign"] = f10.groupby(["young","pastup"]).apply(summ)
    out["n grid 10d all trends"] = g[g.h==10].groupby("trend").apply(summ)
    return out
