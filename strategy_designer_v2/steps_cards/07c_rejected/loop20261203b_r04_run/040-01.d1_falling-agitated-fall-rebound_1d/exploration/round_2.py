def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float).values; n=len(c)
            r1=np.full(n,np.nan); r1[1:]=c[1:]/c[:-1]-1
            s=pd.Series(r1)
            zp=((s-s.rolling(60,min_periods=20).mean())/s.rolling(60,min_periods=20).std()).values
            f1=np.full(n,np.nan); f1[:-1]=c[1:]/c[:-1]-1
            f2=np.full(n,np.nan); f2[:-2]=c[2:]/c[:-2]-1
            for i in range(n):
                rows.append(dict(coin=coin,w=w,day=str(pd.Timestamp(b["timestamp"].iloc[i]).date()),
                    year=pd.Timestamp(b["timestamp"].iloc[i]).year,trend=b["regime_trend"].iloc[i],ag=b["regime_agitation"].iloc[i],
                    r1=r1[i],z=zp[i],fc=float(b["forecast"].iloc[i]),
                    alloc=float(b["postRebalance_current_allocation"].iloc[i]),f1=f1[i],f2=f2[i],i=i))
    df=pd.DataFrame(rows)
    d1=df.dropna(subset=["f1"]).groupby("coin").f1.mean()
    df["ex"]=df.f1-df.coin.map(d1)
    fa=df[(df.trend=="falling")&(df.ag=="agitated")].dropna(subset=["ex","r1"]).copy()
    out={}
    def clus(g,col="ex"):
        d=g.groupby("day")[col].sum()  # deviations summed per day
        m=g[col].mean(); se=np.sqrt((d**2).sum()-0)/len(g) if len(g)>1 else np.nan
        dm=g.groupby("day")[col].apply(lambda x:(x-m).sum())
        se=np.sqrt((dm**2).sum())/len(g)
        return pd.Series({"n":len(g),"days":g.day.nunique(),"mean_%":m*100,"t_dayclus":m/se if se>0 else np.nan})
    fa["fall"]=(-fa.z).clip(lower=0)
    fa["zb"]=pd.cut(fa.z,[-99,-1.5,-1,-0.5,0,99])
    out["FA by z bucket, day-clustered"]=fa.groupby("zb").apply(clus)
    out["FA forecast>0 by forecast bucket"]=fa[fa.fc>0].assign(fb=pd.cut(fa.fc,[0,3,6,10,15,20.01])).groupby("fb").apply(clus)
    big=fa[fa.z<-0.5]
    out["FA z<-0.5 by window"]=big.groupby("w").apply(clus)
    out["FA z<-0.5 by year"]=big.groupby("year").apply(clus)
    out["FA z<-0.5 by coin"]=big.groupby("coin").apply(clus)
    out["FA z<-0.5 excl 2020"]=clus(big[big.year!=2020])
    out["FA z<-0.5 next 2 days ex"]=clus(big.assign(e2=big.f2-2*big.coin.map(d1)).dropna(subset=["e2"]),"e2")
    # regression slope ex on forecast, all FA bars, and on squared fall
    for nm,x in [("fc",fa.fc),("fall",fa.fall),("fall_sq",fa.fall**2)]:
        sl,ic,r,p,se=stats.linregress(x,fa.ex)
        out[f"slope ex on {nm}"]=f"slope {sl:.5f} t {sl/se:.2f} n {len(fa)}"
    # book: daily mean return on FA days held vs not, by alloc
    fa["pnl"]=fa.alloc*fa.f1
    out["book pnl by z bucket (bps/bar, sum)"]=fa.groupby("zb").agg(n=("pnl","size"),mean_bps=("pnl",lambda x:x.mean()*1e4),sum_pct=("pnl",lambda x:x.sum()*100),alloc=("alloc","mean"))
    out["FA calm comparison z<-0.5"]=clus(df[(df.trend=="falling")&(df.ag=="calm")&(df.z<-0.5)].dropna(subset=["ex"]))
    return out
