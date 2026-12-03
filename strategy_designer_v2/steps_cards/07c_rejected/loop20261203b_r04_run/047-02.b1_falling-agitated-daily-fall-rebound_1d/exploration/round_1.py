def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    # coin mean returns over all windows per horizon
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            o = b["open"].astype(float).values
            h = b["high"].astype(float).values
            l = b["low"].astype(float).values
            n = len(b)
            r1 = np.full(n, np.nan); r1[1:] = c[1:]/c[:-1]-1
            r3 = np.full(n, np.nan); r3[3:] = c[3:]/c[:-3]-1
            rng = (h-l); cl = np.where(rng>0,(c-l)/rng,np.nan)
            vol = pd.Series(r1).rolling(60,min_periods=20).std().values
            for i in range(n):
                d = {"coin":coin,"win":w,"pos":i,"r1":r1[i],"r3":r3[i],"cl":cl[i],"vol":vol[i],
                     "fa": (b.loc[i,"regime_trend"]=="falling") and (b.loc[i,"regime_agitation"]=="agitated"),
                     "year": pd.Timestamp(b.loc[i,"timestamp"]).year}
                for H in (1,2,3,5):
                    d[f"f{H}"] = c[i+H]/c[i]-1 if i+H<n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    out = {}
    # coin drift per horizon (non-overlapping all windows)
    for H in (1,2,3,5):
        g = df[df.pos % H == 0]
        m = g.groupby("coin")[f"f{H}"].mean()
        df[f"x{H}"] = df[f"f{H}"] - df.coin.map(m)
    fa = df[df.fa & df.r1.notna()].copy()
    fa["z"] = fa.r1/fa.vol
    fa["zq"] = pd.qcut(fa.z, 5, labels=False)
    def tt(s):
        s = s.dropna(); 
        return pd.Series({"mean%":s.mean()*100,"t":stats.ttest_1samp(s,0).statistic if len(s)>2 else np.nan,"n":len(s)})
    tab = {}
    for H in (1,2,3,5):
        g = fa[fa.pos % H == 0]
        tab[f"x{H}"] = g.groupby("zq")[f"x{H}"].apply(lambda s: s.mean()*100)
        tab[f"t{H}"] = g.groupby("zq")[f"x{H}"].apply(lambda s: tt(s)["t"])
    tab["n1"] = fa.groupby("zq").size()
    tab["zmean"] = fa.groupby("zq").z.mean()
    out["FA quintile of z-scored 1d ret: excess fwd %"] = pd.DataFrame(tab)
    dn = fa[fa.r1<0]
    out["FA down days by coin x1"] = dn.groupby("coin").x1.apply(tt).unstack()
    out["FA down days by year x1"] = dn.groupby("year").x1.apply(tt).unstack()
    out["FA down days corr z vs x1,x3"] = pd.Series({"x1":stats.spearmanr(dn.z,dn.x1,nan_policy='omit')[0],
        "x3":stats.spearmanr(dn.z,dn.x3,nan_policy='omit')[0]})
    # close location on down days
    dn = dn.copy(); dn["clq"] = pd.qcut(dn.cl,3,labels=False)
    out["FA down days by close-location tercile"] = pd.DataFrame({k:dn[dn.pos%H==0].groupby("clq")[k].mean()*100 for H,k in ((1,"x1"),(3,"x3"))})
    # 3-day fall
    fa3 = fa[fa.r3.notna()].copy(); fa3["q3"]=pd.qcut(fa3.r3/fa3.vol,5,labels=False)
    out["FA 3d-return quintile: excess fwd %"] = pd.DataFrame({f"x{H}":fa3[fa3.pos%H==0].groupby("q3")[f"x{H}"].mean()*100 for H in (1,3,5)})
    out["FA 3d quintile t x3"] = fa3[fa3.pos%3==0].groupby("q3").x3.apply(lambda s: tt(s)["t"])
    # outside regime for comparison
    al = df[df.r1.notna()&~df.fa].copy(); al["z"]=al.r1/al.vol; al["zq"]=pd.qcut(al.z,5,labels=False)
    out["non-FA quintile excess x1 %"] = al.groupby("zq").x1.apply(tt).unstack()
    return out
