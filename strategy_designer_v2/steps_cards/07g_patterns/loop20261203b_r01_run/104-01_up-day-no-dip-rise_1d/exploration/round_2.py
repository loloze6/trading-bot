def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    h=3
    frames=[]
    drift={}
    for coin,ws in data["bars"].items():
        allr=[]
        for w,b in ws.items():
            c=b["close"].values
            for i in range(0,len(b)-h,h):
                allr.append(c[i+h]/c[i]-1)
        drift[coin]=np.mean(allr)
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            o,hi,lo,c=[b[k].astype(float) for k in ["open","high","low","close"]]
            rng=hi-lo
            mr=rng.rolling(20,min_periods=10).mean()
            b["lw"]=(np.minimum(o,c)-lo)/mr
            b["dip"]=(o-lo)/mr
            b["cl"]=(c-lo)/rng.replace(0,np.nan)
            b["up"]=c>o
            b["r1n"]=(c/c.shift(1)-1)/(mr/c)
            b["fwd"]=c.shift(-h)/c-1
            b["ex"]=b["fwd"]-drift[coin]
            b["ca"]=(b["regime_trend"]=="choppy")&(b["regime_agitation"]=="agitated")
            b["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            b["i"]=np.arange(len(b))
            b["coin"]=coin;b["win"]=w
            frames.append(b[["lw","dip","cl","up","r1n","fwd","ex","ca","wd","i","coin","win"]])
    D=pd.concat(frames)
    D=D[D["ca"]&D["ex"].notna()]
    out={}
    res=[]
    for off in [0,1,2]:
        g=D[(D["i"]%h)==off]
        for sub,name in [(g,"all"),(g[g["up"]],"up"),(g[~g["up"]],"down")]:
            for f in ["lw","dip","cl"]:
                x=sub[[f,"ex"]].dropna()
                if len(x)<30: continue
                q=x[f].rank(pct=True)
                a=x["ex"][q<=1/3];z=x["ex"][q>2/3]
                res.append([off,name,f,len(x),a.mean(),z.mean(),stats.ttest_ind(z,a,equal_var=False).statistic,stats.spearmanr(x[f],x["ex"]).correlation])
    out["terc_by_offset"]=pd.DataFrame(res,columns=["off","days","feat","n","low_third","high_third","t_hi_lo","rho"])
    # lw within close-location thirds (offset 0)
    g=D[(D["i"]%h)==0].dropna(subset=["lw","cl"]).copy()
    g["clq"]=pd.qcut(g["cl"],3,labels=False)
    r2=[]
    for k,s in g.groupby("clq"):
        q=s["lw"].rank(pct=True)
        a=s["ex"][q<=0.5];z=s["ex"][q>0.5]
        r2.append([k,len(s),a.mean(),z.mean(),stats.ttest_ind(z,a,equal_var=False).statistic])
    out["lw_within_cl"]=pd.DataFrame(r2,columns=["cl_third","n","lw_low_half","lw_high_half","t_hi_lo"])
    wr=[]
    for off in [0,1,2]:
        g=D[(D["i"]%h)==off]
        for wd,s in g.groupby("wd"):
            wr.append([off,wd,len(s),s["ex"].mean(),s["ex"].mean()/s["ex"].std()*np.sqrt(len(s))])
    out["weekday_by_off"]=pd.DataFrame(wr,columns=["off","wd","n","mean","t"]).pivot(index="wd",columns="off",values="t")
    # book daily returns in regime by weekday
    dd=[]
    for coin,ws in data["days"].items():
        for w,d in ws.items():
            dd.append(d.assign(wd=pd.to_datetime(d["day"]).dt.weekday))
    dd=pd.concat(dd).dropna(subset=["book_return"])
    dd=dd[dd["book_return"]!=0]
    out["book_active_days_wd"]=dd.groupby("wd")["book_return"].agg(["count","mean",lambda s:s.mean()/s.std()*np.sqrt(len(s))])
    return out
