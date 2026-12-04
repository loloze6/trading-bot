def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"].astype(float)
            r=c.pct_change()
            sd=r.shift(1).rolling(20).std()
            z=r/sd
            ret10=c/c.shift(10)-1
            df=pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(len(b)),
                "day":pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "reg":((b["regime_trend"]=="choppy")&(b["regime_agitation"]=="agitated")).values,
                "r":r,"z":z,"ret10":ret10,"z10":ret10/(sd*np.sqrt(10)),
                "f1":c.shift(-1)/c-1,"year":pd.to_datetime(b["timestamp"]).dt.year})
            for h in [2,5]:
                df["f%d"%h]=c.shift(-h)/c-1
            rows.append(df)
    A=pd.concat(rows,ignore_index=True)
    out={}
    R=A[A.reg].copy()
    mu2=A[(A.pos%2)==0].f2.mean(); mu5=A[(A.pos%5)==0].f5.mean()
    out["drift"]=pd.Series({"mu2":mu2,"mu5":mu5})
    # condition alone vs with signal, grid 2
    G=R[(R.pos%2)==0].dropna(subset=["f2","z","ret10"]).copy()
    G["ex"]=G.f2-mu2
    G["big"]=G.z<-0.75; G["neg10"]=G.ret10<0
    out["cells_2d"]=G.groupby(["neg10","big"]).ex.agg(["mean","count","std"]).round(4)
    G5=R[(R.pos%5)==0].dropna(subset=["f5","z","ret10"]).copy()
    G5["ex"]=G5.f5-mu5
    G5["big"]=G5.z<-0.75; G5["neg10"]=G5.ret10<0
    out["cells_5d"]=G5.groupby(["neg10","big"]).ex.agg(["mean","count"]).round(4)
    # graded: down days, slope of ex on fall within neg10 and pos10
    d=G[G.z<0]
    res={}
    for k,s in d.groupby("neg10"):
        sl=stats.linregress(-s.z,s.ex); res[str(k)]={"slope":sl.slope,"t":sl.slope/sl.stderr,"n":len(s),"mean":s.ex.mean()}
    sl=stats.linregress(-d.z.clip(upper=0)*0+(-d.z)*(d.ret10<0),d.ex)
    res["fall_x_neg10"]={"slope":sl.slope,"t":sl.slope/sl.stderr,"n":len(d),"mean":d.ex.mean()}
    # combined depth: z10 (10-day fall in usual moves) graded on down days
    sl=stats.linregress(-d.z10,d.ex); res["z10_on_down"]={"slope":sl.slope,"t":sl.slope/sl.stderr,"n":len(d),"mean":np.nan}
    out["grading_split"]=pd.DataFrame(res).T.round(4)
    # book sim: signal fall, but stay long the base (hold) and add the scaled fall; vs hold
    def sim(fun,k,cost=0.003):
        res=[]
        for (coin,w),g in A.groupby(["coin","w"]):
            g=g.sort_values("pos").copy()
            p=fun(g,k).where(g.reg,0.0).fillna(0).clip(0,1)
            turn=p.diff().abs().fillna(p.abs())
            g["bk"]=p*g.f1-turn*cost/2; g["hd"]=g.f1
            res.append(g[g.reg].dropna(subset=["f1"]))
        Rr=pd.concat(res); D=Rr.groupby("day")[["bk","hd"]].mean()
        sh=lambda x:x.mean()/x.std()*np.sqrt(365)
        dd=lambda x:(np.cumprod(1+x)/np.maximum.accumulate(np.cumprod(1+x))-1).min()
        return pd.Series({"book_sh":sh(D.bk),"hold_sh":sh(D.hd),"diff":sh(D.bk)-sh(D.hd),"book_bps":D.bk.mean()*1e4,"dd":dd(D.bk.values)})
    fall=lambda g,k:((-g.z).clip(lower=0)).where(g.reg,0).rolling(k,min_periods=1).sum()/2
    fall10=lambda g,k:((-g.z).clip(lower=0)*(1+(-g.z10).clip(lower=0))).where(g.reg,0).rolling(k,min_periods=1).sum()/2
    fallneg=lambda g,k:((-g.z).clip(lower=0)*(g.ret10<0)).where(g.reg,0).rolling(k,min_periods=1).sum()/1.5
    tab={}
    for k in [2,5]:
        tab["fall_k%d"%k]=sim(fall,k)
        tab["fall_x_depth10_k%d"%k]=sim(fall10,k)
        tab["fall_only_neg10_k%d"%k]=sim(fallneg,k)
    tab["hold"]=sim(lambda g,k:pd.Series(1.0,index=g.index),1,0)
    out["books"]=pd.DataFrame(tab).T.round(3)
    return out
