def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, ws in bars.items():
        for h in [2,3,5,10]:
            vals=[]
            for w, b in ws.items():
                c = b["close"].values
                idx = np.arange(0, len(c)-h, h)
                vals += list(c[idx+h]/c[idx]-1)
            drift[(coin,h)] = np.mean(vals) if vals else np.nan
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r1 = c.pct_change()
            sd = r1.rolling(20).std()
            z3 = (c/c.shift(3)-1)/sd
            reg = (b["regime_trend"]=="rising")&(b["regime_agitation"]=="agitated")
            yr = pd.to_datetime(b["timestamp"]).dt.year
            for h in [2,3,5,10]:
                fwd = c.shift(-h)/c-1
                grid = (np.arange(len(b)) % h)==0
                m = grid & reg & (z3<0) & fwd.notna() & z3.notna()
                for i in np.where(m)[0]:
                    rows.append(dict(coin=coin,window=w,h=h,z3=z3[i],fc=b["forecast"][i],
                                     unus=-(fwd[i]-drift[(coin,h)]),tot=-fwd[i],year=yr[i],
                                     day=str(b["timestamp"][i])[:10]))
    df = pd.DataFrame(rows)
    def summ(g):
        d = g.groupby("day")["unus"].sum()
        n=len(d)
        t = d.mean()/(d.std(ddof=1)/np.sqrt(n))*1 if n>1 else np.nan
        return pd.Series(dict(n=len(g),days=n,unus=g["unus"].mean(),tot=g["tot"].mean(),t_day=t))
    out = {}
    out["by_h"] = df.groupby("h").apply(summ)
    df["zbin"] = df.groupby("h")["z3"].transform(lambda s: pd.qcut(s,4,labels=["deep","q2","q3","shallow"]))
    out["by_h_zbin"] = df.groupby(["h","zbin"]).apply(summ)
    d10 = df[df.h==10]
    out["h10_by_coin"] = d10.groupby("coin").apply(summ)
    out["h10_by_year"] = d10.groupby("year").apply(summ)
    d5 = df[df.h==5]
    out["h5_by_coin"] = d5.groupby("coin").apply(summ)
    out["corr_z3_unus_by_h"] = df.groupby("h").apply(lambda g: pd.Series(dict(rho=stats.spearmanr(g.z3,g.unus)[0], p=stats.spearmanr(g.z3,g.unus)[1])))
    return out
