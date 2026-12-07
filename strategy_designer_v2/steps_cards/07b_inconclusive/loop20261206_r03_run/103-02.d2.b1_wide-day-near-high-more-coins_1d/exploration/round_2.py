def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    def prep(df):
        df = df.copy()
        df["ret"] = df["close"].pct_change()
        sd = df["ret"].rolling(20).std()
        df["width"] = (df["high"]-df["low"])/df["close"]/sd
        mx = df["close"].rolling(20).max()
        df["near"] = 1/(1+(mx-df["close"])/mx*100)
        df["upday"] = (df["close"] > df["open"]).astype(int)
        df["inreg"] = (df["regime_trend"]=="rising") & (df["regime_agitation"]=="agitated")
        return df
    P = {c:{w:prep(d) for w,d in ws.items()} for c,ws in bars.items()}
    def cases(h, need_fc=False):
        rows=[]
        for c,ws in P.items():
            allr=[]
            for w,d in ws.items():
                cl=d["close"].values
                for i in range(0,len(d)-h,h): allr.append(cl[i+h]/cl[i]-1)
            drift=np.mean(allr)
            for w,d in ws.items():
                cl=d["close"].values
                for i in range(0,len(d)-h,h):
                    r=d.iloc[i]
                    if r["inreg"] and (r["forecast"]>0 or not need_fc):
                        rows.append(dict(coin=c,window=w,day=str(r["timestamp"])[:10],
                          width=r["width"],near=r["near"],up=r["upday"],ex=cl[i+h]/cl[i]-1-drift))
        df=pd.DataFrame(rows).dropna()
        df["wr"]=df.groupby("coin")["width"].rank(pct=True)
        df["nr"]=df.groupby("coin")["near"].rank(pct=True)
        return df
    def slope_t(df,x):
        if len(df)<10: return (np.nan,np.nan)
        X=df[x].values; y=df["ex"].values
        Xc=X-X.mean(); b=(Xc*(y-y.mean())).sum()/(Xc**2).sum()
        e=y-y.mean()-b*Xc
        g=pd.Series(Xc*e).groupby(df["day"].values).sum()
        se=np.sqrt((g**2).sum())/(Xc**2).sum()
        return (b, b/se)
    rows=[]; rows2=[]
    for h in [1,2,3,5,10]:
        df=cases(h)
        top=df[df.wr>=0.8].ex; bot=df[df.wr<=0.2].ex
        rows.append(dict(h=h,n=len(df),t_wr=slope_t(df,"wr")[1],t_nr=slope_t(df,"nr")[1],
            t_wr_up=slope_t(df[df.up==1],"wr")[1],t_wr_down=slope_t(df[df.up==0],"wr")[1],
            t_wr_nearhalf=slope_t(df[df.nr>=0.5],"wr")[1],
            top_minus_bot=top.mean()-bot.mean(),welch=stats.ttest_ind(top,bot,equal_var=False).statistic))
        for w,g in df.groupby("window"):
            if h==5: rows2.append(dict(window=w,n=len(g),t_wr=slope_t(g,"wr")[1],t_nr=slope_t(g,"nr")[1]))
    return {"width_within_coin_all_regime_days":pd.DataFrame(rows),"by_window_h5":pd.DataFrame(rows2)}
