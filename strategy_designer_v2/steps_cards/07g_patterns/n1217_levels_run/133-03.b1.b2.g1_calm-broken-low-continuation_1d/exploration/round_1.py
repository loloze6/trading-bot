def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=10
    rows=[]; daily=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].values; lo=b["low"].values; n=len(b)
            # swing lows confirmed 2 bars later
            sw=np.full(n,False)
            for i in range(2,n-2):
                if lo[i]==lo[i-2:i+3].min(): sw[i]=True
            brk=np.zeros(n); depth=np.zeros(n)
            for t in range(n):
                lv=[lo[i] for i in range(max(0,t-90),t-2) if sw[i]]
                if not lv: brk[t]=np.nan; continue
                lv=np.array(lv); above=lv[lv>=c[t]]
                if len(above)==0: continue
                best=0;bl=None
                for L in above:
                    k=(np.abs(lv-L)/L<=0.02).sum()
                    if k>best: best=k;bl=L
                brk[t]=best; depth[t]=(bl/c[t]-1)
            fwd=np.full(n,np.nan); fwd[:n-H]=c[H:]/c[:n-H]-1
            r1=np.full(n,np.nan); r1[1:]=c[1:]/c[:-1]-1
            vol=pd.Series(r1).rolling(20).std().values
            nxt=np.full(n,np.nan); nxt[:-1]=r1[1:]
            df=pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(n),"fwd":fwd,"brk":brk,"depth":depth,
              "tr":b["regime_trend"].values,"ag":b["regime_agitation"].values,"fc":b["forecast"].values,
              "al":b["postRebalance_current_allocation"].values,"r1":r1,"z":r1/vol,"nxt":nxt,
              "wd":pd.to_datetime(b["timestamp"]).dt.weekday.values})
            rows.append(df)
    d=pd.concat(rows)
    mu=d[d.pos%H==0].groupby("coin")["fwd"].mean()
    d["ex"]=d["fwd"]-d["coin"].map(mu)
    g=d[(d.pos%H==0)&d.ex.notna()].copy()
    g["state"]=np.where(g.brk>0,"broken","none")
    def summ(x):
        return pd.Series({"n":len(x),"mean_ex%":100*x.ex.mean(),"t":x.ex.mean()/(x.ex.std()/np.sqrt(len(x))) if len(x)>2 else np.nan})
    out={}
    out["fwd10 by trend x ag x state"]=g.groupby(["tr","ag","state"]).apply(summ)
    gb=g[g.brk>0].copy()
    gb["touch"]=pd.cut(gb.brk,[0,1,2,3,100])
    out["broken: by touches x ag"]=gb.groupby(["ag","touch"]).apply(summ)
    gb["dq"]=pd.qcut(gb.depth,4,duplicates="drop")
    out["broken: by depth quartile x ag"]=gb.groupby(["ag","dq"]).apply(summ)
    # daily: after large moves
    dd=d[d.nxt.notna()&d.z.notna()].copy()
    dd["zb"]=pd.cut(dd.z,[-99,-2,-1,1,2,99])
    out["next day ret by z bucket x ag"]=dd.groupby(["ag","zb"]).apply(lambda x: pd.Series({"n":len(x),"mean%":100*x.nxt.mean(),"t":x.nxt.mean()/(x.nxt.std()/np.sqrt(len(x)))}))
    out["next day by weekday"]=dd.groupby("wd").apply(lambda x: pd.Series({"n":len(x),"mean%":100*x.nxt.mean(),"t":x.nxt.mean()/(x.nxt.std()/np.sqrt(len(x)))}))
    # book gain on calm days by trend
    dd["gain"]=dd.al*dd.nxt
    out["position gain by trend (calm, in pos)"]=dd[(dd.ag=="calm")&(dd.al!=0)].groupby("tr").apply(lambda x: pd.Series({"n":len(x),"mean_bps":1e4*x.gain.mean(),"t":x.gain.mean()/(x.gain.std()/np.sqrt(len(x)))}))
    return out
