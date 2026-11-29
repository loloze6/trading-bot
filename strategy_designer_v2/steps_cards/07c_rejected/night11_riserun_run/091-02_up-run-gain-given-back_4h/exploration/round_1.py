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
            prevlen=np.r_[0,runlen[:-1]]
            prevgain=np.r_[np.nan,gain[:-1]]
            usual=pd.Series(np.abs(r)).rolling(180,min_periods=60).mean().values
            # 60d trend recomputed
            tr=pd.Series(c).pct_change(360).values
            vol30=pd.Series(r).rolling(180).std()
            ag=vol30.rolling(2190,min_periods=360).apply(lambda x:(x<=x[-1]).mean(),raw=True).values
            d=pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(n),"ts":pd.to_datetime(b["timestamp"]),
                            "runlen":runlen,"z":gain/usual,"gain":gain,"prevlen":prevlen,
                            "prevz":prevgain/usual,"regime":b["regime"].values,"tr":tr,"ag":ag,
                            "fc":b["forecast"].values})
            for h in [3,6,12,18,36]:
                d["f%d"%h]=np.r_[c[h:]/c[:-h]-1,[np.nan]*h]
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    D["day"]=D["ts"].dt.floor("D"); D["year"]=D["ts"].dt.year
    for h in [3,6,12,18,36]:
        g=D[D.pos%h==0]
        drift=g.groupby("coin")["f%d"%h].mean()
        D["x%d"%h]=D["f%d"%h]-D["coin"].map(drift)
    def stat(s,h):
        s=s[s.pos%h==0].dropna(subset=["x%d"%h])
        if len(s)<5: return pd.Series({"n":len(s)})
        x=s["x%d"%h]; m=x.mean()
        ds=(x-m).groupby(s["day"]).sum()
        se=np.sqrt((ds**2).sum())/len(x)
        return pd.Series({"n":len(x),"days":s.day.nunique(),"mean_x%":100*m,"t":m/se if se>0 else np.nan,"meanfwd%":100*s["f%d"%h].mean()})
    out={}
    fall=D[D.regime=="unknown"]
    run=fall[fall.runlen>0]
    out["falling_run_by_h"]=pd.DataFrame({h:stat(run,h) for h in [3,6,12,18,36]}).T
    run["zb"]=pd.qcut(run["z"],4,labels=False,duplicates="drop")
    out["falling_run_z_q_18"]=run.groupby("zb").apply(lambda s:stat(s,18))
    out["falling_run_z_q_6"]=run.groupby("zb").apply(lambda s:stat(s,6))
    run["lb"]=run.runlen.clip(upper=5)
    out["falling_runlen_18"]=run.groupby("lb").apply(lambda s:stat(s,18))
    out["falling_runlen_6"]=run.groupby("lb").apply(lambda s:stat(s,6))
    # run just ended (first down bar after run)
    end=fall[(fall.runlen==0)&(fall.prevlen>0)].copy()
    end["lb"]=end.prevlen.clip(upper=5)
    # for ended, use all bars (not grid) since event-based, but report grid-free mean with day clustering
    def stat_ev(s,h):
        s=s.dropna(subset=["x%d"%h]); x=s["x%d"%h]; m=x.mean()
        ds=(x-m).groupby(s["day"]).sum(); se=np.sqrt((ds**2).sum())/len(x)
        return pd.Series({"n":len(x),"days":s.day.nunique(),"mean_x%":100*m,"t":m/se})
    out["falling_ended_runlen_18"]=end.groupby("lb").apply(lambda s:stat_ev(s,18))
    out["falling_ended_runlen_3"]=end.groupby("lb").apply(lambda s:stat_ev(s,3))
    out["falling_run_by_coin_18"]=run.groupby("coin").apply(lambda s:stat(s,18))
    out["falling_run_by_year_18"]=run.groupby("year").apply(lambda s:stat(s,18))
    run["agb"]=np.where(run.ag>0.5,"agitated",np.where(run.ag.notna(),"calm","na"))
    out["falling_run_by_ag_18"]=run.groupby("agb").apply(lambda s:stat(s,18))
    allrun=D[(D.runlen>0)&D.tr.notna()].copy()
    allrun["prof"]=np.where(allrun.tr>0.1,"rising",np.where(allrun.tr<-0.1,"falling","choppy"))
    allrun["lb"]=allrun.runlen.clip(upper=5)
    out["allprof_runlen_18"]=allrun.groupby(["prof","lb"]).apply(lambda s:stat(s,18))
    return out
