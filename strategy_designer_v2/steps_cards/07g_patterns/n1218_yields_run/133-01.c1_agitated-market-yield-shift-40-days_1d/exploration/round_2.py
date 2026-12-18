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
            y10 = b["us_10y_yield"].astype(float).ffill()
            d2 = y2 - y2.shift(20); z = d2 / d2.abs().rolling(365, min_periods=60).mean()
            d10 = y10 - y10.shift(20); z10 = d10 / d10.abs().rolling(365, min_periods=60).mean()
            r1 = c.pct_change()
            n = len(b)
            for h in [5, 10, 20]:
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, ts=b["timestamp"].iloc[i],
                                     z=z.iloc[i], z10=z10.iloc[i],
                                     tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                                     fwd=c.iloc[i+h]/c.iloc[i]-1))
    df = pd.DataFrame(rows)
    df["day"] = pd.to_datetime(df["ts"]).dt.floor("D")
    df["year"] = pd.to_datetime(df["ts"]).dt.year
    df["ex"] = df["fwd"] - df.groupby(["coin","h"])["fwd"].transform("mean")
    def graded(s, col):
        s = s.dropna(subset=[col,"ex"])
        if len(s) < 15: return (np.nan, np.nan, len(s), 0)
        g = s.assign(p=-s[col].clip(-3,3)*s["ex"]).groupby("day")["p"].sum()
        t = g.mean()/(g.std(ddof=1)/np.sqrt(len(g)))
        rho = stats.spearmanr(s[col], s["ex"])[0]
        return (g.mean(), t, len(g), rho)
    res=[]
    for h in [5,10,20]:
        sh=df[df.h==h]
        for reg in ["all","falling","rising","choppy","agitated","calm","falling_agitated","falling_calm"]:
            if reg=="all": s=sh
            elif reg in ("agitated","calm"): s=sh[sh.ag==reg]
            elif "_" in reg: a,bq=reg.split("_"); s=sh[(sh.tr==a)&(sh.ag==bq)]
            else: s=sh[sh.tr==reg]
            for col in ["z","z10"]:
                m,t,nd,rho=graded(s,col)
                res.append(dict(h=h,reg=reg,sig=col,mean=m,t=t,days=nd,rho=rho))
    out["graded -z x excess, daysum t"] = pd.DataFrame(res).round(4)
    # falling regime z10 5d by year stability
    s=df[(df.h==5)&(df.tr=="falling")].dropna(subset=["z10"])
    s=s.assign(p=-np.sign(s.z10)*s.ex)
    out["falling z10 5d sign-bet by year"] = s.groupby("year")["p"].agg(["mean","count"]).round(4)
    # 20d: lowest z quintile t
    s=df[df.h==20].dropna(subset=["z"])
    s=s.assign(q=pd.qcut(s.z,5,labels=False))
    g=s[s.q==0].groupby("day")["ex"].mean()
    out["20d q0 excess daily t"] = f"mean {g.mean():.4f} t {g.mean()/(g.std(ddof=1)/np.sqrt(len(g))):.2f} days {len(g)}"
    # weekday of book returns
    dd=[]
    for coin,wins in data["days"].items():
        for w,d in wins.items():
            d=d.copy(); d["wd"]=pd.to_datetime(d["day"]).dt.weekday; dd.append(d)
    D=pd.concat(dd).dropna(subset=["coin_return"])
    wk=D.groupby("wd")["coin_return"].agg(["mean","std","count"])
    wk["t"]=wk["mean"]/(wk["std"]/np.sqrt(wk["count"]))
    out["coin return by weekday"]=wk.round(5)
    # after large own moves (daily), next 5d
    D=D.sort_values("day")
    return out
