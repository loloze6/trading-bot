def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            df=pd.DataFrame({"coin":coin,"w":w,"i":np.arange(len(b)),
                "ts":pd.to_datetime(b["timestamp"]),"close":b["close"],
                "pos":b["postRebalance_current_allocation"].fillna(0),
                "fc":b["forecast"].fillna(0),
                "inr":(b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")})
            df["r1"]=df.close.shift(-1)/df.close-1
            lr=np.log(df.close).diff()
            df["vol20"]=lr.rolling(20).std()
            for h in [3,5,10,20]:
                df[f"f{h}"]=df.close.shift(-h)/df.close-1
            for p in [5,10,20]:
                df[f"s{p}"]=np.log(df.close/df.close.shift(p))/(df.vol20*np.sqrt(p))
            # days since regime start (within window)
            grp=(df.inr!=df.inr.shift()).cumsum()
            df["age"]=df.groupby(grp).cumcount()+1
            df.loc[~df.inr,"age"]=np.nan
            df["day"]=df.ts.dt.floor("D")
            rows.append(df)
    d=pd.concat(rows,ignore_index=True)
    out={}
    def clus_t(y,x,day):
        X=np.column_stack([np.ones(len(x)),x]); beta=np.linalg.lstsq(X,y,rcond=None)[0]
        e=y-X@beta; XtXi=np.linalg.inv(X.T@X)
        S=np.zeros((2,2))
        for _,idx in pd.Series(range(len(y))).groupby(day.values):
            sc=(X[idx.values]*e[idx.values][:,None]).sum(0); S+=np.outer(sc,sc)
        V=XtXi@S@XtXi; return beta[1]/np.sqrt(V[1,1])
    def mean_t_day(v,day):
        s=pd.Series(v.values).groupby(day.values).sum(); n=len(v)
        se=np.sqrt((s**2).sum())/n
        return v.mean()/se, s.size
    res=[]
    for h in [3,5,10,20]:
        gs=[g[g.i%h==0] for _,g in d.groupby(["coin","w"])]
        A=pd.concat(gs); dr=A.groupby("coin")[f"f{h}"].mean()
        G=A[A.inr].dropna(subset=[f"f{h}","s5","s20"]).copy()
        G["ex"]=G[f"f{h}"]-G.coin.map(dr)
        t_ex,nd=mean_t_day(G.ex,G.day)
        r={"h":h,"n":len(G),"days":nd,"ex_pct":G.ex.mean()*100,"t_ex_day":t_ex}
        for p in ["s5","s10","s20"]:
            r[f"t_{p}"]=clus_t(G.ex.values,G[p].values,G.day)
        L=G[G.s5>0]; r["t_s5_up_only"]=clus_t(L.ex.values,L.s5.values,L.day); r["n_up"]=len(L)
        L=G[G.s20>0]; r["t_s20_up_only"]=clus_t(L.ex.values,L.s20.values,L.day)
        r["t_age"]=clus_t(G.ex.values,G.age.values,G.day)
        res.append(r)
    out["grid"]=pd.DataFrame(res)
    # in-regime excess 10d by coin and window
    gs=[g[g.i%10==0] for _,g in d.groupby(["coin","w"])]
    A=pd.concat(gs); dr=A.groupby("coin")["f10"].mean()
    G=A[A.inr].dropna(subset=["f10"]).copy(); G["ex"]=G.f10-G.coin.map(dr)
    out["ex10_by_coin"]=G.groupby("coin").agg(n=("ex","size"),ex_pct=("ex",lambda x:x.mean()*100))
    out["ex10_by_window"]=G.groupby("w").agg(n=("ex","size"),ex_pct=("ex",lambda x:x.mean()*100))
    G["q20"]=pd.qcut(G.s20.rank(method="first"),4,labels=False)
    out["ex10_by_s20_quart"]=G.dropna(subset=["s20"]).groupby("q20").agg(n=("ex","size"),s20=("s20","mean"),ex_pct=("ex",lambda x:x.mean()*100))
    G["qa"]=pd.qcut(G.age.rank(method="first"),4,labels=False)
    out["ex10_by_age_quart"]=G.groupby("qa").agg(n=("ex","size"),age=("age","mean"),ex_pct=("ex",lambda x:x.mean()*100))
    # book long-only vs actual, daily in regime
    R=d[d.inr].dropna(subset=["r1"]).copy()
    R["g"]=R.pos*R.r1; R["gl"]=R.pos.clip(lower=0)*R.r1; R["hold"]=R.r1
    dd=R.groupby(["w","day"])[["g","gl","hold"]].mean()
    out["daily_sharpe"]=pd.Series({k:dd[k].mean()/dd[k].std()*np.sqrt(365) for k in ["g","gl","hold"]}|{"days":len(dd)})
    return out
