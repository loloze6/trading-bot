def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    H=[1,2,3,5]
    drift={}
    for coin,ws in data["bars"].items():
        # drift per horizon over all windows, non-overlapping
        for h in H:
            vals=[]
            for w,b in ws.items():
                c=b["close"].values
                idx=np.arange(0,len(c)-h,h)
                vals+=list(c[idx+h]/c[idx]-1)
            drift[(coin,h)]=np.mean(vals) if vals else np.nan
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"]; rng=(b["high"]-b["low"]).replace(0,np.nan)
            d=pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(len(b)),
                "day":pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "year":pd.to_datetime(b["timestamp"]).dt.year,
                "cl":(c-b["low"])/rng,
                "r1":c/c.shift(1)-1,"r5p":c/c.shift(5)-1,"r20p":c/c.shift(20)-1,
                "r60":b.get("debug_info.components.ret60.last_history_value"),
                "fc":b["forecast"],"tr":b["regime_trend"],"ag":b["regime_agitation"],
                "rngpct":rng/c})
            for h in H:
                d[f"f{h}"]=c.shift(-h)/c-1
                d[f"x{h}"]=d[f"f{h}"]-drift[(coin,h)]
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    fc=D[(D.tr=="falling")&(D.ag=="calm")].copy()
    out={}
    def tclus(s,days):
        g=s.groupby(days).sum(); n=len(g)
        if n<3: return np.nan
        return g.mean()/(g.std(ddof=1)/np.sqrt(n))
    # excess long-direction return by close location quintile, horizons, grid
    res=[]
    fc["clq"]=pd.qcut(fc["cl"],5,labels=False)
    for h in H:
        sub=fc[fc.pos%h==0].dropna(subset=[f"x{h}","cl"])
        for q,g in sub.groupby("clq"):
            res.append({"h":h,"clq":q,"n":len(g),"mean_excess_long%":100*g[f"x{h}"].mean(),"t":tclus(g[f"x{h}"],g.day)})
    out["fallcalm_by_closeloc_q"]=pd.DataFrame(res)
    # high close cases by ret60 tercile (computed from window when debug missing)
    hc=fc[fc.cl>0.5].copy()
    res=[]
    for h in H:
        sub=hc[hc.pos%h==0].dropna(subset=[f"x{h}","r20p"])
        sub["q"]=pd.qcut(sub["r20p"],3,labels=False)
        for q,g in sub.groupby("q"):
            res.append({"h":h,"r20_terc":q,"n":len(g),"mean_r20":g.r20p.mean(),"excess_long%":100*g[f"x{h}"].mean(),"t":tclus(g[f"x{h}"],g.day)})
    out["highclose_by_20d_return"]=pd.DataFrame(res)
    # by coin and year, high close, h=1
    g=hc.dropna(subset=["x1"])
    out["highclose_by_coin_h1"]=g.groupby("coin")["x1"].agg(["count","mean"]).assign(mean=lambda x:x["mean"]*100)
    out["highclose_by_year_h1"]=g.groupby("year")["x1"].agg(["count","mean"]).assign(mean=lambda x:x["mean"]*100)
    # all falling calm, by 1-day return sign and range size
    a=fc.dropna(subset=["x1","r1"]).copy()
    a["r1q"]=pd.qcut(a.r1,5,labels=False)
    out["fallcalm_by_1d_return_q_h1_h3"]=a.groupby("r1q").apply(lambda g: pd.Series({"n":len(g),"r1":g.r1.mean()*100,"x1%":g.x1.mean()*100,"t1":tclus(g.x1,g.day),"x3%":g.x3.mean()*100})).reset_index()
    a["r5q"]=pd.qcut(a.r5p,5,labels=False)
    out["fallcalm_by_5d_return_q"]=a.groupby("r5q").apply(lambda g: pd.Series({"n":len(g),"r5":g.r5p.mean()*100,"x1%":g.x1.mean()*100,"t1":tclus(g.x1,g.day),"x3%":g.x3.mean()*100,"x5%":g.x5.mean()*100})).reset_index()
    # correlation closeloc vs next return in falling calm vs other regimes
    cc=[]
    for (tr,ag),g in D.dropna(subset=["cl","x1"]).groupby(["tr","ag"]):
        if len(g)>100:
            r,p=stats.spearmanr(g.cl,g.x1); cc.append({"tr":tr,"ag":ag,"n":len(g),"rho":r,"p":p,"hc_minus_lc%":100*(g[g.cl>0.5].x1.mean()-g[g.cl<=0.5].x1.mean())})
    out["closeloc_vs_next_by_regime"]=pd.DataFrame(cc)
    out["fallcalm_drift_all_x1%"]=float(fc.x1.mean()*100)
    return out
