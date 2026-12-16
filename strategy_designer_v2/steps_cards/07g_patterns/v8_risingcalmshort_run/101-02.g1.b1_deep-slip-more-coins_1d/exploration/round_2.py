def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=10
    drift={}
    for coin,ws in data["bars"].items():
        allg=[]
        for w,b in ws.items():
            c=b["close"].astype(float).reset_index(drop=True)
            allg+=list((c.shift(-H)/c-1).iloc[::H].dropna())
        drift[coin]=np.mean(allg)
    feats=["slip","ret1","usual","usual_rel","dist_hi60","slip_x_usual"]
    per_off={f:[] for f in feats}
    base=[]
    daily=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float); r=c.pct_change()
            sd30=r.rolling(30,min_periods=20).std()
            sd90=r.rolling(90,min_periods=45).std()
            d=pd.DataFrame({"fwd":c.shift(-H)/c-1,
                "slip":(c/c.rolling(20).max()-1)/sd30,
                "ret1":r/sd30,"usual":sd30,"usual_rel":sd30/sd90,
                "dist_hi60":(c/c.rolling(60,min_periods=40).max()-1)/sd30,
                "rc":(b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm"),
                "pos":b["postRebalance_current_allocation"].astype(float),
                "nxt":c.shift(-1)/c-1})
            d["slip_x_usual"]=d["slip"]*d["usual"]
            d["ex"]=d["fwd"]-drift[coin]; d["coin"]=coin; d["win"]=w; d["off"]=np.arange(len(d))%H
            base.append(d)
    D=pd.concat(base)
    R=D[D.rc].dropna(subset=["ex"])
    out={}
    # robustness across the 10 grid offsets
    rows=[]
    for off in range(H):
        x=R[R.off==off]
        row={"off":off,"n":len(x)}
        for f in feats:
            y=x[[f,"ex"]].dropna()
            row[f]=stats.spearmanr(y[f],y.ex)[0] if len(y)>20 else np.nan
        rows.append(row)
    T=pd.DataFrame(rows).set_index("off")
    out["rho_by_offset"]=T
    out["rho_offset_mean_and_share_pos"]=pd.DataFrame({"mean":T[feats].mean(),"share_pos":(T[feats]>0).mean()})
    # two-way: slip tercile x usual tercile on all bars (overlapping, descriptive only), mean ex
    y=R.dropna(subset=["slip","usual"]).copy()
    y["sq"]=pd.qcut(y.slip,3,labels=["deep","mid","near"]); y["uq"]=pd.qcut(y.usual,3,labels=["lowvol","mid","highvol"])
    out["ex_slip_by_usual_allbars"]=y.pivot_table(index="sq",columns="uq",values="ex",aggfunc="mean")
    out["n_slip_by_usual"]=y.pivot_table(index="sq",columns="uq",values="ex",aggfunc="count")
    # book on days in position: next-day gain by slip tercile
    P=D[(D.rc)&(D.pos<0)].dropna(subset=["nxt","slip"]).copy()
    P["g"]=P.pos*P.nxt
    P["sq"]=pd.qcut(P.slip,3,labels=["deep","mid","near"])
    out["book_gain_by_slip"]=P.groupby("sq").g.agg(["count","mean","std"])
    P["uq"]=pd.qcut(P.usual,3,labels=["lowvol","mid","highvol"])
    out["book_gain_by_usual"]=P.groupby("uq").g.agg(["count","mean","std"])
    out["share_in_pos_rc"]=(D[D.rc].pos<0).mean()
    return out
