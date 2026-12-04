def explore(data):
    import numpy as np, pandas as pd
    def clus_slope(x,y,g):
        x=np.asarray(x,float);y=np.asarray(y,float);g=np.asarray(g)
        X=np.column_stack([np.ones(len(x)),x]);b,*_=np.linalg.lstsq(X,y,rcond=None);e=y-X@b
        A=np.linalg.inv(X.T@X);S=pd.DataFrame(X*e[:,None]).groupby(g).sum().values
        G=len(S);V=A@(S.T@S)@A*G/(G-1)
        return b[1],b[1]/np.sqrt(V[1,1]),len(x),G
    drift={};rows=[]
    H=[1,2,3,5]
    for coin,wins in data["bars"].items():
        allr={h:[] for h in H}
        for w,b in wins.items():
            c=b["close"].values
            for h in H:
                idx=np.arange(0,len(b)-h,h);allr[h]+=list(c[idx+h]/c[idx]-1)
        drift[coin]={h:np.mean(v) for h,v in allr.items()}
        for w,b in wins.items():
            b=b.reset_index(drop=True);c=b["close"].values
            rng=(b["high"]-b["low"]).replace(0,np.nan)
            near=((b["high"]-b["open"])/rng).values
            fc=b["forecast"].values
            for t in range(len(b)):
                if not fc[t]>0: continue
                r={"coin":coin,"w":w,"t":t,"fc":fc[t],"near":near[t],"cloc":((c[t]-b["low"].iloc[t])/rng.iloc[t]),
                   "day":str(b["timestamp"].iloc[t])[:10],"year":pd.Timestamp(b["timestamp"].iloc[t]).year,
                   "wn":int(w[1:])}
                for h in H:
                    r[f"x{h}"]=(c[t+h]/c[t]-1-drift[coin][h]) if t+h<len(b) else np.nan
                    r[f"g{h}"]=(t%h==0)
                rows.append(r)
    d=pd.DataFrame(rows);out={}
    res={}
    for h in H:
        s=d[d[f"g{h}"]].dropna(subset=[f"x{h}"])
        res[f"fc_h{h}"]=clus_slope(s.fc,s[f"x{h}"],s.day)+(s[f"x{h}"].mean(),)
        res[f"near_h{h}"]=clus_slope(s.near,s[f"x{h}"],s.day)+(s[f"x{h}"].mean(),)
        res[f"cloc_h{h}"]=clus_slope(s.cloc,s[f"x{h}"],s.day)+(s[f"x{h}"].mean(),)
    out["grid_slopes(slope,t,n,days,meanx)"]=pd.DataFrame(res,index=["slope","t","n","days","meanx"]).T
    s=d[d.g3].dropna(subset=["x3"]).copy()
    s["fq"]=pd.qcut(s.fc,4,labels=False,duplicates="drop")
    out["x3_by_fc_quartile"]=s.groupby("fq").agg(fc=("fc","mean"),near=("near","mean"),x3=("x3","mean"),n=("x3","size"))
    s1=d[d.g1].dropna(subset=["x1"]).copy();s1["fq"]=pd.qcut(s1.fc,4,labels=False,duplicates="drop")
    out["x1_by_fc_quartile"]=s1.groupby("fq").agg(fc=("fc","mean"),x1=("x1","mean"),n=("x1","size"))
    yr={}
    for y,g in s.groupby("year"):
        if len(g)>15: yr[y]=clus_slope(g.fc,g.x3,g.day)+(g.x3.mean(),)
    out["x3_fc_by_year"]=pd.DataFrame(yr,index=["slope","t","n","days","meanx"]).T
    cn={}
    for y,g in s.groupby("coin"):
        cn[y]=clus_slope(g.fc,g.x3,g.day)+(g.x3.mean(),)
    out["x3_fc_by_coin"]=pd.DataFrame(cn,index=["slope","t","n","days","meanx"]).T
    s["half"]=np.where(s.wn<=12,"w1-12","w13-18")
    hh={}
    for y,g in s.groupby("half"): hh[y]=clus_slope(g.fc,g.x3,g.day)+(g.x3.mean(),)
    out["x3_fc_by_half"]=pd.DataFrame(hh,index=["slope","t","n","days","meanx"]).T
    out["corr_fc_near"]=d[["fc","near","cloc"]].corr()
    return out
