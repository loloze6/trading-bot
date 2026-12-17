def explore(data):
    import numpy as np, pandas as pd
    H=10
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].values; lo=b["low"].values; n=len(b)
            sw=np.full(n,False)
            for i in range(2,n-2):
                if lo[i]==lo[i-2:i+3].min(): sw[i]=True
            brk=np.zeros(n); depth=np.zeros(n)
            for t in range(n):
                lv=[lo[i] for i in range(max(0,t-90),t-2) if sw[i]]
                if not lv: continue
                lv=np.array(lv); above=lv[lv>=c[t]]
                if len(above)==0: continue
                best=0;bl=None
                for L in above:
                    k=(np.abs(lv-L)/L<=0.02).sum()
                    if k>best: best=k;bl=L
                brk[t]=best; depth[t]=(bl/c[t]-1)
            # days since the close went below (run length of broken state)
            run=np.zeros(n)
            for t in range(n):
                run[t]=(run[t-1]+1 if t>0 and brk[t]>0 else (1 if brk[t]>0 else 0))
            fwd=np.full(n,np.nan); fwd[:n-H]=c[H:]/c[:n-H]-1
            r1=np.full(n,np.nan); r1[1:]=c[1:]/c[:-1]-1
            nxt=np.full(n,np.nan); nxt[:-1]=r1[1:]
            ts=pd.to_datetime(b["timestamp"])
            rows.append(pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(n),"fwd":fwd,"brk":brk,"depth":depth,"run":run,
              "tr":b["regime_trend"].values,"ag":b["regime_agitation"].values,"fc":b["forecast"].values,
              "al":b["postRebalance_current_allocation"].values,"nxt":nxt,"day":ts.dt.floor("D").values,"yr":ts.dt.year.values}))
    d=pd.concat(rows)
    mu=d[d.pos%H==0].groupby("coin")["fwd"].mean()
    d["ex"]=d["fwd"]-d["coin"].map(mu)
    def ct(x,col="ex"):
        x=x[x[col].notna()]
        s=x.groupby("day")[col].sum(); nd=len(s)
        m=x[col].mean()
        se=np.sqrt(((s - x.groupby("day")[col].count()*m)**2).sum())/len(x) if nd>1 else np.nan
        return pd.Series({"n":len(x),"days":nd,"mean%":100*m,"t_day":m/se if se and se>0 else np.nan})
    out={}
    cal=d[d.ag=="calm"].copy()
    cal["sign"]=np.sign(cal.al)
    cal["gain"]=cal.al*cal.nxt
    out["calm: position sign x broken (share, gain bps)"]=cal[cal.nxt.notna()].groupby([cal.sign,cal.brk>0]).agg(n=("gain","size"),gain_bps=("gain",lambda x:1e4*x.mean()))
    out["calm: forecast sign when not broken"]=cal[cal.brk==0].groupby(np.sign(cal[cal.brk==0].fc)).size()
    g=d[(d.pos%H==0)&d.ex.notna()]
    gc=g[g.ag=="calm"].copy()
    gc["state"]=np.where(gc.brk>0,"broken","none")
    out["calm grid: state x trend (day t)"]=gc.groupby(["tr","state"]).apply(ct)
    gb=gc[gc.brk>0].copy()
    gb["dq"]=pd.qcut(gb.depth,3,labels=["shallow","mid","deep"])
    out["calm broken: depth tercile (day t)"]=gb.groupby("dq").apply(ct)
    out["calm broken: depth tercile x trend"]=gb.groupby(["tr","dq"]).apply(ct)
    gb["rb"]=pd.cut(gb.run,[0,3,10,30,999])
    out["calm broken: days below level"]=gb.groupby("rb").apply(ct)
    out["calm broken: by year"]=gb.groupby("yr").apply(ct)
    out["calm broken: by coin"]=gb.groupby("coin").apply(ct)
    return out
