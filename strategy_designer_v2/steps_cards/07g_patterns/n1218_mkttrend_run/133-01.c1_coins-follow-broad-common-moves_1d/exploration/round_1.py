def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=5
    rows=[]; drows=[]
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float)
            oc=[k for k in b.columns if k.startswith("other_close_")]
            O=b[oc].astype(float)
            olr=np.log(O).diff()
            mkt=olr.mean(axis=1,skipna=True)
            clr=np.log(c).diff()
            m3=mkt.rolling(3).sum(); c3=clr.rolling(3).sum()
            sd3=m3.abs().rolling(60,min_periods=20).mean().shift(1)
            br=np.sign(olr).mean(axis=1).rolling(3).mean()
            fwd=c.shift(-H)/c-1
            mfwd=np.exp(mkt.shift(-1).rolling(H).sum().shift(-(H-1)))-1
            cvol=clr.rolling(20).std()
            c1=clr
            idx=np.arange(0,len(b),H)
            for i in idx:
                if pd.isna(fwd.iloc[i]): continue
                rows.append(dict(coin=coin,w=w,ts=b["timestamp"].iloc[i],fwd=fwd.iloc[i],mfwd=mfwd.iloc[i],
                    mz=m3.iloc[i]/sd3.iloc[i] if sd3.iloc[i]>0 else np.nan,gap=(m3.iloc[i]-c3.iloc[i]),
                    c3=c3.iloc[i],c1=c1.iloc[i],br=br.iloc[i],vol=cvol.iloc[i],
                    tr=b["regime_trend"].iloc[i],ag=b["regime_agitation"].iloc[i],
                    wd=pd.Timestamp(b["timestamp"].iloc[i]).dayofweek))
            d=data["days"][coin][w]
            drows.append(pd.DataFrame({"br":d["book_return"].values,"cr":d["coin_return"].values}))
    df=pd.DataFrame(rows)
    drift=df.groupby("coin")["fwd"].transform("mean")
    df["ex"]=df["fwd"]-drift
    df["sd"]=df.groupby("coin")["fwd"].transform("std")
    df["exz"]=df["ex"]/df["sd"]
    df["rel"]=df["fwd"]-df["mfwd"]
    df["day"]=pd.to_datetime(df["ts"]).dt.floor("D")
    def dayt(x,y):
        d=df.loc[x.index].assign(v=y).groupby("day")["v"].sum()
        return d.mean()/d.std()*np.sqrt(len(d)) if len(d)>2 else np.nan
    out={}
    def tab(key,colx,qs=5):
        g=df.dropna(subset=[colx,"ex"]).copy()
        g["q"]=pd.qcut(g[colx],qs,labels=False,duplicates="drop")
        r=g.groupby("q").agg(x=(colx,"mean"),ex=("ex","mean"),exz=("exz","mean"),rel=("rel","mean"),n=("ex","size"))
        r["t"]=g.groupby("q")["ex"].apply(lambda s: s.mean()/s.std()*np.sqrt(len(s)))
        out[key]=r.round(4)
    tab("market 3d z quintile -> coin 5d",'mz')
    tab("gap(mkt3-coin3) quintile -> coin 5d",'gap')
    tab("coin own 3d return quintile",'c3')
    tab("coin 1d return quintile",'c1')
    tab("coin 20d vol quintile",'vol')
    # gap signed by market sign within broad moves
    g=df.dropna(subset=["gap","mz","br"]).copy()
    g=g[g.br.abs()>=0.5]
    g["sg"]=np.sign(g.mz)
    g["lag"]=g.gap*g.sg  # positive = coin lagged market direction
    g["sex"]=g.ex*g.sg; g["srel"]=g.rel*g.sg
    g["q"]=pd.qcut(g.lag,4,labels=False)
    out["broad moves: lag quartile -> signed coin ex / rel"]=g.groupby("q").agg(lag=("lag","mean"),sex=("sex","mean"),srel=("srel","mean"),n=("sex","size")).round(4)
    # regime
    df["reg"]=df.tr+" "+df.ag
    out["regime: c3 vs ex corr"]=df.dropna(subset=["c3"]).groupby("reg").apply(lambda s: pd.Series({"n":len(s),"corr":stats.spearmanr(s.c3,s.ex)[0],"mean_ex":s.ex.mean(),"corr_mz":stats.spearmanr(s.mz.fillna(0),s.ex)[0]})).round(3)
    out["weekday mean ex"]=df.groupby("wd")["ex"].agg(["mean","count"]).round(4)
    dd=pd.concat(drows).dropna()
    out["book vs coin daily corr"]=float(np.corrcoef(dd.br,dd.cr)[0,1])
    return out
