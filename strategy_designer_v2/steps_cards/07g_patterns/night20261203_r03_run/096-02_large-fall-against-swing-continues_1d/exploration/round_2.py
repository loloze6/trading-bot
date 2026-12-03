def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out={}
    frames=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]; r1=c.pct_change()
            sd30=r1.shift(1).rolling(30,min_periods=20).std()
            sd10=r1.rolling(10,min_periods=8).std()
            sd60=r1.rolling(60,min_periods=40).std()
            b["z1"]=r1/sd30
            b["volexp"]=sd10/sd60
            b["dd20z"]=(c/c.rolling(20,min_periods=10).max()-1)/(sd30*np.sqrt(20))
            b["dd60z"]=(c/c.rolling(60,min_periods=30).max()-1)/(sd30*np.sqrt(60))
            b["down3"]=(r1<0).astype(float).rolling(3).sum()
            b["z3"]=(c/c.shift(3)-1)/(sd30*np.sqrt(3))
            b["coin"]=coin; b["win"]=w; b["pos"]=np.arange(len(b))
            for H in [1,3,5,10]:
                b[f"fwd{H}"]=c.shift(-H)/c-1
            frames.append(b)
    B=pd.concat(frames,ignore_index=True)
    res=[]
    for H in [1,3,5,10]:
        G=B[(B.pos%H==0)].dropna(subset=[f"fwd{H}"]).copy()
        drift=G.groupby("coin")[f"fwd{H}"].mean()
        G["short"]=-(G[f"fwd{H}"]-G["coin"].map(drift))
        RC=G[(G.regime_trend=="rising")&(G.regime_agitation=="calm")]
        for f in ["z1","z3","dd20z","dd60z","volexp","down3"]:
            d=RC.dropna(subset=[f])
            rho,p=stats.spearmanr(d[f],d["short"])
            q=pd.qcut(d[f].rank(method="first"),5,labels=False)
            lo=d.loc[q==0,"short"]; hi=d.loc[q==4,"short"]
            res.append({"H":H,"f":f,"n":len(d),"rho":round(rho,3),"p":round(p,4),
                        "q1":lo.mean(),"t_q1":stats.ttest_1samp(lo,0).statistic,
                        "q5":hi.mean(),"t_q5":stats.ttest_1samp(hi,0).statistic})
    out["rc_features_by_H"]=pd.DataFrame(res)
    # same z1 and volexp in rising agitated, H=5
    G=B[B.pos%5==0].dropna(subset=["fwd5"]).copy()
    drift=G.groupby("coin")["fwd5"].mean()
    G["short"]=-(G["fwd5"]-G["coin"].map(drift))
    res=[]
    for reg in [("rising","calm"),("rising","agitated")]:
        d0=G[(G.regime_trend==reg[0])&(G.regime_agitation==reg[1])]
        for f in ["z1","volexp","dd20z"]:
            d=d0.dropna(subset=[f]); rho,p=stats.spearmanr(d[f],d["short"])
            res.append({"reg":"_".join(reg),"f":f,"n":len(d),"rho":rho,"p":p})
    out["rc_vs_ra"]=pd.DataFrame(res)
    RC=G[(G.regime_trend=="rising")&(G.regime_agitation=="calm")]
    out["rc_by_win_count_mean"]=RC.groupby("win")["short"].agg(["mean","count"])
    # book trades
    T=[]
    for coin,ws in data["trades"].items():
        for w,t in ws.items():
            t=t.copy(); t["coin"]=coin; T.append(t)
    T=pd.concat(T) if T else pd.DataFrame()
    if len(T):
        out["trades"]=pd.Series({"n":len(T),"mean_net":T["net_profit_loss_percent"].mean(),
            "win_share":(T["net_profit_loss_percent"]>0).mean(),
            "t":stats.ttest_1samp(T["net_profit_loss_percent"],0).statistic,
            "mean_days":T["duration_minutes"].mean()/1440})
    return out
