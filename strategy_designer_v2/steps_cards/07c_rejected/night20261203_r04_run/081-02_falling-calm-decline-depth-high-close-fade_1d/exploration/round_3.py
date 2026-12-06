def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=[1,2,3,5]
    drift={}; rows=[]
    for coin,ws in data["bars"].items():
        for h in H:
            vals=[]
            for w,b in ws.items():
                c=b["close"].values; idx=np.arange(0,len(c)-h,h)
                vals+=list(c[idx+h]/c[idx]-1)
            drift[(coin,h)]=np.mean(vals) if vals else np.nan
        for w,b in ws.items():
            b=b.reset_index(drop=True); c=b["close"]; rng=(b["high"]-b["low"]).replace(0,np.nan)
            ts=pd.to_datetime(b["timestamp"])
            d=pd.DataFrame({"coin":coin,"w":w,"wn":int(w[1:]),"pos":np.arange(len(b)),"day":ts.dt.floor("D"),"year":ts.dt.year,
                "cl":(c-b["low"])/rng,"r5":c/c.shift(5)-1,"r10":c/c.shift(10)-1,
                "tr":b["regime_trend"],"ag":b["regime_agitation"]})
            for h in H: d[f"s{h}"]=-(c.shift(-h)/c-1-drift[(coin,h)])
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    fc=D[(D.tr=="falling")&(D.ag=="calm")].copy()
    def tclus(s,days):
        g=s.groupby(days).sum(); n=len(g)
        return np.nan if n<3 else g.mean()/(g.std(ddof=1)/np.sqrt(n))
    out={}
    hc=fc[fc.cl>0.5].copy()
    # high close by 5d and 10d decline terciles, horizons on grid
    res=[]
    for L in ["r5","r10"]:
        for h in H:
            g=hc[hc.pos%h==0].dropna(subset=[f"s{h}",L]).copy()
            g["q"]=pd.qcut(g[L],3,labels=False)
            for q,gg in g.groupby("q"):
                res.append({"L":L,"h":h,"terc":q,"n":len(gg),"mean_L%":100*gg[L].mean(),"short%":100*gg[f"s{h}"].mean(),"t":tclus(gg[f"s{h}"],gg.day)})
    out["hc_by_decline_terc"]=pd.DataFrame(res)
    # graded score cl*(-r10) clipped >=0, all falling calm days, deciles-ish
    a=fc.dropna(subset=["cl","r10","s1"]).copy()
    a["score"]=a.cl.clip(0,1)*(-a.r10).clip(lower=0)
    r,p=stats.spearmanr(a.score,a.s1); out["score_cl_x_r10dec_spearman_h1"]=f"rho {r:.3f} p {p:.4f} n {len(a)}"
    a["sq"]=pd.qcut(a.score.rank(method="first"),4,labels=False)
    out["score_quartiles"]=a.groupby("sq").apply(lambda g: pd.Series({"n":len(g),"score":g.score.mean(),"s1%":100*g.s1.mean(),"t1":tclus(g.s1,g.day),"s2%":100*g.s2.mean()})).reset_index()
    # stability of hc deep r10 by window group and coin
    deep=hc.dropna(subset=["r10","s1"]); deep=deep[deep.r10<deep.r10.quantile(1/3)]
    deep["wg"]=pd.cut(deep.wn,[0,6,10,14,18],labels=["w1-6","w7-10","w11-14","w15-18"])
    out["hc_deep10_by_wgroup"]=deep.groupby("wg").apply(lambda g: pd.Series({"n":len(g),"short%":100*g.s1.mean()}))
    out["hc_deep10_by_coin"]=deep.groupby("coin").apply(lambda g: pd.Series({"n":len(g),"short%":100*g.s1.mean()}))
    # deep 5d fall continuation (all closes), grid horizons, by window group
    res=[]
    for h in H:
        g=fc[fc.pos%h==0].dropna(subset=[f"s{h}","r5"]).copy()
        g["q"]=pd.qcut(g.r5,5,labels=False)
        gg=g[g.q==0]
        res.append({"h":h,"n":len(gg),"short%":100*gg[f"s{h}"].mean(),"t":tclus(gg[f"s{h}"],gg.day),"rest_short%":100*g[g.q>0][f"s{h}"].mean()})
    out["fallcalm_deep5d_continuation"]=pd.DataFrame(res)
    return out
