def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    for c,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.copy().reset_index(drop=True)
            b["coin"]=c; b["wnum"]=int(w[1:])
            cl=b["close"]; r=cl.pct_change()
            sd=r.rolling(20).std()
            b["fallz"]=(r/sd).shift(2)
            b["slipz"]=(cl/cl.shift(2)-1)/sd
            b["prior20"]=cl.shift(3)/cl.shift(23)-1
            b["fwd10"]=cl.shift(-10)/cl-1
            b["nxt"]=cl.shift(-1)/cl-1
            b["onp"]=(b.index%10==0)
            b["reg"]=(b.regime_trend=="falling")&(b.regime_agitation=="calm")
            b["pos"]=b["postRebalance_current_allocation"].fillna(0)
            b["pnl"]=b.pos*b.nxt
            on=b.pos.abs()>1e-9
            b["ep"]=(on & ~on.shift(1,fill_value=False)).cumsum()
            b["on"]=on
            b["reg_next"]=b.reg.shift(-1)
            rows.append(b)
    B=pd.concat(rows,ignore_index=True)
    drift=B[B.onp & B.fwd10.notna()].groupby("coin").fwd10.mean()
    B["ex10"]=-(B.fwd10-B.coin.map(drift))
    B["sig"]=B.reg&(B.fallz<=-2)&(B.slipz<0)
    out={}
    S=B[B.sig & B.fwd10.notna()]
    edges=[-np.inf,-0.17,-0.06,np.inf]
    S=S.assign(g=pd.cut(S.prior20,edges,labels=False))
    out["sig_all_bars_by_prior20"]=S.groupby("g").agg(n=("ex10","size"),ex10=("ex10","mean"),t=("ex10",lambda x: stats.ttest_1samp(x,0).statistic if len(x)>2 else np.nan))
    NS=B[B.reg & ~B.sig & B.onp & B.fwd10.notna()]
    NS=NS.assign(g=pd.cut(NS.prior20,edges,labels=False))
    out["nosig_grid_by_prior20"]=NS.groupby("g").agg(n=("ex10","size"),ex10=("ex10","mean"))
    # sharp falls in falling calm that recovered (slipz>=0)
    RC=B[B.reg&(B.fallz<=-2)&(B.slipz>=0)&B.fwd10.notna()]
    out["recovered_falls"]=pd.Series({"n":len(RC),"ex10":RC.ex10.mean()})
    # episodes from positions
    E=B[B.on].groupby(["coin","wnum","ep"]).agg(dur=("pos","size"),pnl=("pnl","sum"),prior20=("prior20","first"),slipz=("slipz","first"),fallz=("fallz","first"),absz=("pos",lambda x:x.abs().mean()),regend=("reg_next","last"),inreg_share=("reg","mean"))
    E["g"]=pd.cut(E.prior20,edges,labels=False)
    out["ep_by_prior20"]=E.groupby("g").agg(n=("pnl","size"),pnl=("pnl","sum"),mean=("pnl","mean"),worst=("pnl","min"))
    E["short"]=E.dur<10
    out["ep_by_short"]=E.groupby("short").agg(n=("pnl","size"),pnl=("pnl","sum"),mean=("pnl","mean"),worst=("pnl","min"),regend=("regend","mean"))
    E["gs"]=pd.qcut(E.slipz,3,labels=False,duplicates="drop")
    out["ep_by_slipz"]=E.groupby("gs").agg(n=("pnl","size"),lo=("slipz","min"),hi=("slipz","max"),pnl=("pnl","sum"),size=("absz","mean"),worst=("pnl","min"))
    out["ep_by_win"]=E.groupby("wnum").agg(n=("pnl","size"),pnl=("pnl","sum"),worst=("pnl","min"))
    # daily path of the worst episodes: max adverse
    B["cum"]=B.groupby(["coin","wnum","ep"]).pnl.cumsum().where(B.on)
    mae=B[B.on].groupby(["coin","wnum","ep"]).cum.min()
    E["mae"]=mae
    out["mae_vs_final"]=pd.Series({"share_mae_below_-3pct":(E.mae<-0.03).mean(),"final_of_those":E.pnl[E.mae<-0.03].mean(),"final_others":E.pnl[E.mae>=-0.03].mean(),"n":len(E)})
    return out
