def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"]; h=b["high"]; l=b["low"]
            r1=c.pct_change()
            sd=r1.rolling(20,min_periods=10).std()
            d=pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(len(b))})
            d["rc"]=((b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")).values
            d["r1"]=r1.values
            d["r1z"]=(r1/sd).values
            d["cl"]=((c-l)/(h-l).replace(0,np.nan)).values
            d["rng"]=((h-l)/c/sd).values
            d["volr"]=(b["volume"]/b["volume"].rolling(20,min_periods=10).mean()).values
            d["fc"]=b["forecast"].values
            for H in (1,2,3):
                d[f"f{H}"]=(c.shift(-H)/c-1).values
                d[f"g{H}"]=(d["pos"]%H==0)
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    for H in (1,2,3):
        g=D[D[f"g{H}"]&D[f"f{H}"].notna()]
        D[f"a{H}"]=D[f"f{H}"]-D["coin"].map(g.groupby("coin")[f"f{H}"].mean())
    out={}
    def tq(x,f,a,k=5):
        q=pd.qcut(x[f].rank(method="first"),k,labels=False)
        m=x.groupby(q)[a].agg(["mean","count"])
        return m
    s=D[D.rc&D.g2&D.a2.notna()].copy()
    out["cl quintiles all days H2 (adj, raw)"]=pd.concat([tq(s,"cl","a2"),tq(s,"cl","f2")["mean"].rename("raw")],axis=1).round(4)
    for nm,sub in [("up",s[s.r1>0]),("down",s[s.r1<=0])]:
        x=sub[["cl","a2"]].dropna()
        sl=stats.linregress(x.cl,x.a2)
        out[f"cl slope {nm} days H2"]=pd.Series({"slope":sl.slope,"t":sl.slope/sl.stderr,"n":len(x)})
    # stretch = cl * r1z on up days
    s["stretch"]=s.cl*s.r1z.clip(lower=0)
    x=s[s.r1>0][["stretch","a2","f2"]].dropna()
    sl=stats.linregress(x.stretch,x.a2)
    out["stretch slope up days H2"]=pd.Series({"slope":sl.slope,"t":sl.slope/sl.stderr,"n":len(x)})
    out["stretch terciles up days"]=pd.concat([tq(x,"stretch","a2",3),tq(x,"stretch","f2",3)["mean"].rename("raw")],axis=1).round(4)
    # cl high-tercile x volr
    s["clhi"]=s.cl>s.cl.quantile(2/3)
    s["vq"]=pd.qcut(s.volr.rank(method="first"),3,labels=False)
    out["cl tercile hi x vol tercile H2 adj"]=s.groupby(["clhi","vq"])["a2"].agg(["mean","count"]).round(4)
    # horizons for cl
    res=[]
    for H in (1,2,3):
        t=D[D.rc&D[f"g{H}"]&D[f"a{H}"].notna()][["cl","a"+str(H)]].dropna()
        sl=stats.linregress(t.cl,t["a"+str(H)])
        res.append({"H":H,"slope":sl.slope,"t":sl.slope/sl.stderr,"n":len(t)})
    out["cl slope by horizon"]=pd.DataFrame(res).round(4)
    # per window sign of cl slope H2 (all offsets grid fixed)
    pw=[]
    for w,t in s.groupby("w"):
        t=t[["cl","a2"]].dropna()
        if len(t)<15: continue
        pw.append({"w":w,"n":len(t),"rho":stats.spearmanr(t.cl,t.a2)[0]})
    out["cl rho per window"]=pd.DataFrame(pw).round(3)
    out["cl rho per coin"]=s.groupby("coin").apply(lambda t: pd.Series({"n":len(t),"rho":stats.spearmanr(t.cl,t.a2,nan_policy="omit")[0]})).round(3)
    # volr and r1z independent of cl: partial via regression
    x=s[["cl","r1z","volr","rng","a2"]].dropna()
    X=np.column_stack([np.ones(len(x)),x.cl,x.r1z,np.log(x.volr),x.rng])
    beta,res_,_,_=np.linalg.lstsq(X,x.a2.values,rcond=None)
    e=x.a2.values-X@beta; s2=e@e/(len(x)-X.shape[1])
    se=np.sqrt(np.diag(s2*np.linalg.inv(X.T@X)))
    out["multi reg H2"]=pd.DataFrame({"beta":beta,"t":beta/se},index=["const","cl","r1z","logvolr","rng"]).round(4)
    return out
