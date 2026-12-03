def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"];h=b["high"];l=b["low"];o=b["open"];v=b["volume"]
            r1=c.pct_change(); sd20=r1.rolling(20).std()
            f=pd.DataFrame({"coin":coin,"win":w,"pos":np.arange(len(b))})
            f["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D").values
            f["year"]=pd.to_datetime(b["timestamp"]).dt.year.values
            f["rc"]=((b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")).values
            for k in [1,2,3,5]: f[f"fwd{k}"]=(c.shift(-k)/c-1).values
            f["loc"]=((c-l)/(h-l)).values
            f["volr"]=np.log(v/v.shift(1).rolling(20).mean()).values
            f["r1z"]=(r1/sd20).values
            f["rangez"]=(((h-l)/c)/((h-l)/c).rolling(20).mean()).values
            f["body"]=((c-o)/(h-l)).values
            f["fc"]=b["forecast"].values
            rows.append(f)
    d=pd.concat(rows); rc=d[d.rc]
    out={}
    def dayt(x,y):
        # regression slope of y on x with day-clustered sums approx: use per-day mean
        z=pd.DataFrame({"x":x,"y":y}).dropna()
        s=stats.linregress(z.x,z.y)
        return s.slope, s.slope/s.stderr, len(z)
    hz=[]
    for k in [1,2,3,5]:
        g=rc[rc.pos%k==0].dropna(subset=[f"fwd{k}","loc"])
        sl,t,n=dayt(g["loc"],g[f"fwd{k}"])
        top=g[g["loc"]>=0.75][f"fwd{k}"]; rest=g[g["loc"]<0.75][f"fwd{k}"]
        hz.append([k,n,sl*100,t,top.mean()*100,len(top),rest.mean()*100,stats.ttest_ind(top,rest,equal_var=False).statistic])
    out["loc_by_horizon"]=pd.DataFrame(hz,columns=["h","n","slope_pct","t","top_q_mean","n_top","rest_mean","welch_t"]).round(3)
    g2=rc[rc.pos%2==0].dropna(subset=["fwd2","loc"]).copy()
    g2["dm"]=g2.fwd2-g2.fwd2.mean()
    # per-day clustered t of slope via day-aggregated cross-products
    g2["xc"]=g2["loc"]-g2["loc"].mean()
    num=(g2.xc*g2.dm).groupby(g2.day).sum()
    out["loc_slope_daycluster_t"]=float(num.sum()/np.sqrt((num**2).sum())*1.0)
    out["n_days_g2"]=int(g2.day.nunique())
    g2["locq"]=pd.cut(g2["loc"],[-0.01,0.25,0.5,0.75,0.9,1.01])
    out["loc_bins_h2"]=g2.groupby("locq").fwd2.agg(["mean","count"])
    def per(gcol):
        r=[]
        for k,gg in g2.groupby(gcol):
            if len(gg)<15: continue
            s=stats.linregress(gg["loc"],gg.fwd2)
            r.append([k,len(gg),s.slope*100,s.slope/s.stderr])
        return pd.DataFrame(r,columns=[gcol,"n","slope_pct","t"]).round(3)
    out["loc_by_coin"]=per("coin"); out["loc_by_year"]=per("year")
    wl=[]
    for w,gg in g2.groupby("win"):
        if len(gg)<8: continue
        wl.append(stats.linregress(gg["loc"],gg.fwd2).slope)
    out["windows_neg_slope_share"]=f"{np.mean(np.array(wl)<0):.2f} of {len(wl)}"
    # interactions: among loc>=0.5, by rangez / volr / r1z / body tertiles
    hi=g2[g2["loc"]>=0.5]
    inter=[]
    for ft in ["rangez","volr","r1z","body"]:
        x=hi.dropna(subset=[ft])
        q=pd.qcut(x[ft].rank(method="first"),3,labels=False)
        m=x.groupby(q).fwd2.agg(["mean","count"])
        inter.append([ft]+list(m["mean"].values*100)+list(m["count"].values))
    out["highclose_by_tertile"]=pd.DataFrame(inter,columns=["feat","t1","t2","t3","n1","n2","n3"]).round(3)
    # multivariate on all rc grid
    x=g2.dropna(subset=["loc","rangez","volr","r1z"])
    X=np.column_stack([np.ones(len(x)),x["loc"],x["rangez"],x["volr"],x["r1z"]])
    beta,res,_,_=np.linalg.lstsq(X,x.fwd2.values,rcond=None)
    e=x.fwd2.values-X@beta; s2=e@e/(len(x)-5); se=np.sqrt(np.diag(s2*np.linalg.inv(X.T@X)))
    out["ols_multi"]=pd.DataFrame({"beta_pct":beta*100,"t":beta/se},index=["c","loc","rangez","volr","r1z"]).round(3)
    return out
