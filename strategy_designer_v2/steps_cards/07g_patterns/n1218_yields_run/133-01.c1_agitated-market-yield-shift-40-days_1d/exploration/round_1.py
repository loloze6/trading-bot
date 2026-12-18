def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            y2 = b["us_2y_yield"].astype(float).ffill()
            y10 = b["us_10y_yield"].astype(float).ffill() if "us_10y_yield" in b else y2*np.nan
            d20 = y2 - y2.shift(20)
            z = d20 / d20.abs().rolling(365, min_periods=60).mean()
            d20_10 = y10 - y10.shift(20)
            z10 = d20_10 / d20_10.abs().rolling(365, min_periods=60).mean()
            curve = (y10 - y2)
            dc = curve - curve.shift(20)
            zc = dc / dc.abs().rolling(365, min_periods=60).mean()
            r1 = c.pct_change()
            r20p = c / c.shift(20) - 1
            vol20 = r1.rolling(20).std()
            n = len(b)
            for h in [5, 10, 20, 40]:
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, i=i, ts=b["timestamp"].iloc[i],
                                     z=z.iloc[i], z10=z10.iloc[i], zc=zc.iloc[i],
                                     past=r20p.iloc[i], vol=vol20.iloc[i],
                                     tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                                     fwd=c.iloc[i+h]/c.iloc[i]-1,
                                     wd=pd.Timestamp(b["timestamp"].iloc[i]).weekday()))
    df = pd.DataFrame(rows)
    df["day"] = pd.to_datetime(df["ts"]).dt.floor("D")
    df["ex"] = df["fwd"] - df.groupby(["coin","h"])["fwd"].transform("mean")
    def daytstat(sub, col):
        s = sub.dropna(subset=[col, "ex"])
        if len(s) < 10: return (np.nan, np.nan, len(s))
        s = s.assign(p=-np.sign(s[col]) * s["ex"])
        g = s.groupby("day")["p"].mean()
        return (g.mean(), g.mean()/(g.std(ddof=1)/np.sqrt(len(g))), len(g))
    res = []
    for h in [5,10,20,40]:
        sh = df[df.h==h]
        for reg in ["all"] + sorted(sh["ag"].dropna().unique().tolist()) + sorted(sh["tr"].dropna().unique().tolist()):
            if reg=="all": s=sh
            elif reg in ("agitated","calm"): s=sh[sh.ag==reg]
            else: s=sh[sh.tr==reg]
            if reg=="unknown": continue
            for col in ["z","z10","zc"]:
                m,t,nd = daytstat(s,col)
                res.append(dict(h=h, reg=reg, sig=col, mean_neg_sign=m, t=t, days=nd))
    out["yield sign bets (minus sign x excess), by regime"] = pd.DataFrame(res).round(4)
    # quintiles of z at 20d horizon
    s = df[(df.h==20)].dropna(subset=["z"])
    s = s.assign(q=pd.qcut(s["z"], 5, labels=False))
    out["20d excess by 2y z quintile"] = s.groupby("q").agg(zmean=("z","mean"), ex=("ex","mean"), n=("ex","size")).round(4)
    # past own return: momentum/reversal at 20d by regime
    res=[]
    for h in [10,20,40]:
        sh=df[df.h==h].dropna(subset=["past","ex"])
        for reg in ["agitated","calm","rising","falling","choppy"]:
            ss = sh[(sh.ag==reg)|(sh.tr==reg)]
            if len(ss)<20: continue
            r,p = stats.spearmanr(ss["past"], ss["ex"])
            res.append(dict(h=h, reg=reg, rho=r, p=p, n=len(ss)))
    out["own 20d past vs fwd excess"] = pd.DataFrame(res).round(4)
    # vol level
    sh=df[df.h==10].dropna(subset=["vol"])
    sh=sh.assign(q=sh.groupby("coin")["vol"].transform(lambda x: pd.qcut(x,3,labels=False,duplicates="drop")))
    out["10d excess by own vol tercile"] = sh.groupby("q")["ex"].agg(["mean","count"]).round(4)
    # book daily by regime
    dd=[]
    for coin,wins in data["days"].items():
        for w,d in wins.items():
            b=data["bars"][coin][w]
            d=d.copy(); d["ag"]=b["regime_agitation"].values[:len(d)] if len(b)==len(d) else np.nan
            d["tr"]=b["regime_trend"].values[:len(d)] if len(b)==len(d) else np.nan
            d["w"]=w; d["coin"]=coin; dd.append(d)
    D=pd.concat(dd)
    out["book by trend"] = D.groupby("tr")["book_return"].agg(["mean","std","count"]).round(5)
    out["book by window"] = D.groupby("w")["book_return"].agg(["mean","count"]).round(5)
    return out
