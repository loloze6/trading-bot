def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float).values
            n=len(c)
            r=np.r_[np.nan, c[1:]/c[:-1]-1]
            up=r>0
            runlen=np.zeros(n,int); start=np.full(n,np.nan)
            for i in range(1,n):
                if up[i]:
                    runlen[i]=runlen[i-1]+1
                    start[i]=start[i-1] if runlen[i-1]>0 else c[i-1]
            gain=c/start-1
            usual=pd.Series(np.abs(r)).rolling(180,min_periods=60).mean().values
            tr=pd.Series(c).pct_change(360).values
            # ordinary rise over same span: return over last k bars, k = runlen (use 3 bars generic)
            r3=pd.Series(c).pct_change(3).values
            d=pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(n),"ts":pd.to_datetime(b["timestamp"]),
                            "runlen":runlen,"z":gain/usual,"z3":r3/usual,"regime":b["regime"].values,"tr":tr,
                            "fc":b["forecast"].values})
            for h in [6,12,18]:
                d["f%d"%h]=np.r_[c[h:]/c[:-h]-1,[np.nan]*h]
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    D["day"]=D["ts"].dt.floor("D"); D["year"]=D["ts"].dt.year
    for h in [6,12,18]:
        g=D[D.pos%h==0]
        drift=g.groupby("coin")["f%d"%h].mean()
        D["x%d"%h]=D["f%d"%h]-D["coin"].map(drift)
    def slope(s,h,xcol):
        s=s[s.pos%h==0].dropna(subset=["x%d"%h,xcol])
        if len(s)<10: return pd.Series({"n":len(s)})
        x=s[xcol].values; y=s["x%d"%h].values
        X=np.c_[np.ones(len(x)),x]; XtX=np.linalg.inv(X.T@X); bta=XtX@X.T@y; e=y-X@bta
        days=s["day"].values
        M=np.zeros((2,2))
        for dd,idx in pd.Series(range(len(x))).groupby(days):
            sc=(X[idx.values]*e[idx.values,None]).sum(0); M+=np.outer(sc,sc)
        V=XtX@M@XtX
        m=y.mean(); ds=pd.Series(y-m).groupby(days).sum(); se=np.sqrt((ds**2).sum())/len(y)
        return pd.Series({"n":len(y),"days":len(set(days)),"mean_x%":100*m,"t_mean":m/se,"slope%":100*bta[1],"t_slope":bta[1]/np.sqrt(V[1,1])})
    out={}
    fall=D[D.regime=="unknown"]
    run=fall[fall.runlen>0]
    out["fall_run_slope_z"]=pd.DataFrame({h:slope(run,h,"z") for h in [6,12,18]}).T
    run2=run.copy(); run2["lz"]=np.log1p(run2.z.clip(lower=0))
    out["fall_run_slope_logz"]=pd.DataFrame({h:slope(run2,h,"lz") for h in [6,12,18]}).T
    out["fall_run_slope_fc"]=pd.DataFrame({h:slope(run2.assign(af=run2.fc.abs()),h,"af") for h in [6,12,18]}).T
    # comparison: rises over 3 bars with a down bar mixed in (not a run of >=3), falling
    nr=fall[(fall.runlen<3)&(fall.z3>0)]
    rr=fall[(fall.runlen>=3)]
    out["fall_3bar_rise_mixed_vs_run_6"]=pd.DataFrame({"mixed":slope(nr,6,"z3"),"run3plus":slope(rr,6,"z3")}).T
    out["fall_3bar_rise_mixed_vs_run_12"]=pd.DataFrame({"mixed":slope(nr,12,"z3"),"run3plus":slope(rr,12,"z3")}).T
    out["fall_run_6_by_coin"]=run.groupby("coin").apply(lambda s:slope(s,6,"z"))
    out["fall_run_6_by_year"]=run.groupby("year").apply(lambda s:slope(s,6,"z"))
    out["fall_run_6_by_w"]=run.assign(wn=run.w.str[1:].astype(int)).assign(wb=lambda s:(s.wn-1)//6).groupby("wb").apply(lambda s:slope(s,6,"z"))
    allr=D[(D.runlen>0)&D.tr.notna()].copy()
    allr["prof"]=np.where(allr.tr>0.1,"rising",np.where(allr.tr<-0.1,"falling","choppy"))
    out["allprof_slope_6"]=allr.groupby("prof").apply(lambda s:slope(s,6,"z"))
    out["allprof_slope_12"]=allr.groupby("prof").apply(lambda s:slope(s,12,"z"))
    return out
