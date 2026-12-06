import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows=[]; coin_all={}
    for coin,wins in data["bars"].items():
        allr=[]
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float).values; o=b["open"].astype(float).values
            h=b["high"].astype(float).values; l=b["low"].astype(float).values
            v=b["volume"].astype(float).values
            n=len(c)
            r1=np.r_[np.nan,c[1:]/c[:-1]-1]
            ts=pd.to_datetime(b["timestamp"])
            for i in range(0,n-10,10):
                allr.append(c[i+10]/c[i]-1)
            for i in range(0,n-10,10):
                if b["regime_trend"].iat[i]!="rising" or b["regime_agitation"].iat[i]!="calm": continue
                if i<20: continue
                rr=r1[i-19:i+1]
                rows.append(dict(coin=coin,w=w,day=ts.iat[i].normalize().value,
                    fwd=c[i+10]/c[i]-1, upshare=np.mean(rr>0), ret20=c[i]/c[i-20]-1,
                    ret5=c[i]/c[i-5]-1, ret1=r1[i], vol20=np.nanstd(rr),
                    dist_hi=c[i]/np.max(h[i-19:i+1])-1,
                    clv=(c[i]-l[i])/(h[i]-l[i]) if h[i]>l[i] else np.nan,
                    volratio=np.mean(v[i-4:i+1])/np.mean(v[i-19:i+1]) if np.mean(v[i-19:i+1])>0 else np.nan,
                    steady=pd.to_numeric(b["debug_info.components.steadiness.last_history_value"],errors="coerce").iat[i],
                    fc=b["forecast"].iat[i], wd=ts.iat[i].weekday()))
        coin_all[coin]=np.nanmean(allr)
    d=pd.DataFrame(rows)
    d["ex"]=d["fwd"]-d["coin"].map(coin_all)
    d["r20_per_vol"]=d["ret20"]/d["vol20"]
    out={"n_cases":len(d),"n_days":d["day"].nunique(),"mean_ex":d["ex"].mean(),"mean_fwd":d["fwd"].mean()}
    res=[]
    for f in ["upshare","ret20","ret5","ret1","vol20","dist_hi","clv","volratio","steady","fc","r20_per_vol"]:
        x=d[[f,"ex","day"]].dropna()
        if len(x)<30: continue
        z=(x[f]-x[f].mean())/x[f].std()
        q=pd.qcut(x[f].rank(method="first"),3,labels=False)
        g=x.groupby(q)["ex"].mean()
        # day-clustered slope t
        X=np.c_[np.ones(len(x)),z.values]; y=x["ex"].values
        beta=np.linalg.lstsq(X,y,rcond=None)[0]; e=y-X@beta
        XtXi=np.linalg.inv(X.T@X); S=np.zeros((2,2))
        for _,idx in x.groupby("day").indices.items():
            s=X[idx].T@e[idx]; S+=np.outer(s,s)
        G=x["day"].nunique(); V=XtXi@S@XtXi*G/(G-1)
        res.append(dict(feat=f,n=len(x),slope_per_sd=beta[1],t=beta[1]/np.sqrt(V[1,1]),low=g.iloc[0],mid=g.iloc[1],high=g.iloc[2]))
    out["features"]=pd.DataFrame(res).set_index("feat").round(4)
    out["by_weekday"]=d.groupby("wd")["ex"].agg(["mean","count"]).round(4)
    out["by_coin"]=d.groupby("coin")["ex"].agg(["mean","count"]).round(4)
    # book days
    dd=[]
    for coin,wins in data["days"].items():
        for w,t in wins.items():
            t=t.copy(); t["coin"]=coin; t["w"]=w; dd.append(t)
    D=pd.concat(dd)
    D["wd"]=pd.to_datetime(D["day"]).dt.weekday
    act=D[D["book_return"].abs()>1e-9]
    out["book_active_by_weekday"]=act.groupby("wd")["book_return"].agg(["mean","count"]).round(4)
    out["book_active_by_window"]=act.groupby("w")["book_return"].agg(["mean","count","sum"]).round(4)
    return out
