def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=[1,2,3]
    drift={}
    rows=[]
    for coin,ws in data["bars"].items():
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
            ts=pd.to_datetime(b["timestamp"])
            d=pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(len(b)),"day":ts.dt.floor("D"),"year":ts.dt.year,
                "cl":(c-b["low"])/rng,"r1":c/c.shift(1)-1,"r10":c/c.shift(10)-1,"r20":c/c.shift(20)-1,"r40":c/c.shift(40)-1,
                "r60raw":b.get("debug_info.components.ret60.last_history_value"),
                "fc":b["forecast"],"tr":b["regime_trend"],"ag":b["regime_agitation"]})
            for h in H:
                d[f"x{h}"]=c.shift(-h)/c-1-drift[(coin,h)]
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    fc=D[(D.tr=="falling")&(D.ag=="calm")].copy()
    def tclus(s,days):
        g=s.groupby(days).sum(); n=len(g)
        if n<3: return np.nan
        return g.mean()/(g.std(ddof=1)/np.sqrt(n))
    out={}
    # graded score: close location x depth of 20-day decline (short direction: -x)
    hc=fc[(fc.cl>0.5)].dropna(subset=["x1","r20"]).copy()
    hc["s1"]=-hc.x1
    for L in ["r10","r20","r40","r60raw"]:
        g=hc.dropna(subset=[L])
        r,p=stats.spearmanr(-g[L],g.s1)
        out[f"hc_spearman_depth_{L}"]=f"rho {r:.3f} p {p:.3f} n {len(g)}"
    r,p=stats.spearmanr(fc.dropna(subset=["cl","x1"]).cl,-fc.dropna(subset=["cl","x1"]).x1)
    out["fallcalm_all_spearman_cl_vs_short_next"]=f"rho {r:.3f} p {p:.4f}"
    # test's cases (fc<0) vs high-close cases not selected (fc==0)
    res=[]
    for lab,g in [("fc<0",hc[hc.fc<0]),("fc==0",hc[hc.fc==0]),("all hc",hc),("low close",fc[fc.cl<=0.5].dropna(subset=["x1"]))]:
        res.append({"set":lab,"n":len(g),"short_excess%":-100*g.x1.mean(),"t":tclus(-g.x1,g.day),"mean_r20%":100*g.r20.mean()})
    out["sets_h1"]=pd.DataFrame(res)
    # 2-way: cl halves (0.5-0.75, >0.75) x r20 sign/depth
    hc["clb"]=np.where(hc.cl>0.75,"cl>0.75","cl0.5-0.75")
    hc["r20b"]=pd.cut(hc.r20,[-9,-0.15,-0.05,0.05,9],labels=["<-15%","-15..-5","-5..5",">5%"])
    out["hc_cl_x_r20_short_excess_h1%"]=hc.groupby(["clb","r20b"]).apply(lambda g: pd.Series({"n":len(g),"short%":-100*g.x1.mean(),"t":tclus(-g.x1,g.day)})).reset_index()
    # stability for deep 20d decline + high close: by coin, year, window group
    deep=hc[hc.r20<hc.r20.quantile(1/3)]
    out["deep_hc_by_coin"]=deep.groupby("coin").apply(lambda g: pd.Series({"n":len(g),"short%":-100*g.x1.mean()}))
    out["deep_hc_by_year"]=deep.groupby("year").apply(lambda g: pd.Series({"n":len(g),"short%":-100*g.x1.mean()}))
    # h=2,3 for deep hc on grid
    res=[]
    for h in H:
        g=deep[deep.pos%h==0].dropna(subset=[f"x{h}"])
        res.append({"h":h,"n":len(g),"short%":-100*g[f"x{h}"].mean(),"t":tclus(-g[f"x{h}"],g.day)})
    out["deep_hc_horizons"]=pd.DataFrame(res)
    # same situation in falling agitated (theory: weaker)
    fa=D[(D.tr=="falling")&(D.ag=="agitated")&(D.cl>0.5)].dropna(subset=["x1","r20"])
    fa_deep=fa[fa.r20<fa.r20.quantile(1/3)]
    out["falling_agitated_hc_deep_vs_all"]=pd.DataFrame([{"set":"all","n":len(fa),"short%":-100*fa.x1.mean(),"t":tclus(-fa.x1,fa.day)},{"set":"deep","n":len(fa_deep),"short%":-100*fa_deep.x1.mean(),"t":tclus(-fa_deep.x1,fa_deep.day)}])
    return out
