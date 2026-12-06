import numpy as np, pandas as pd

def clt(x, f, cols):
    X=np.c_[np.ones(len(x))]+0
    X=np.column_stack([np.ones(len(x))]+[((x[c]-x[c].mean())/x[c].std()).values for c in cols])
    y=x["ex"].values
    beta=np.linalg.lstsq(X,y,rcond=None)[0]; e=y-X@beta
    XtXi=np.linalg.inv(X.T@X); S=np.zeros((X.shape[1],)*2)
    for _,idx in x.groupby("day").indices.items():
        s=X[idx].T@e[idx]; S+=np.outer(s,s)
    G=x["day"].nunique(); V=XtXi@S@XtXi*G/(G-1)
    return beta[1], beta[1]/np.sqrt(V[1,1])

def explore(data):
    rows=[]; coin_all={}
    for coin,wins in data["bars"].items():
        allr=[]
        for w,b in wins.items():
            b=b.reset_index(drop=True); c=b["close"].astype(float).values
            for i in range(0,len(c)-10,10): allr.append(c[i+10]/c[i]-1)
        coin_all[coin]=np.nanmean(allr)
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float).values; h=b["high"].astype(float).values
            n=len(c); r1=np.r_[np.nan,c[1:]/c[:-1]-1]
            ts=pd.to_datetime(b["timestamp"])
            for off in range(10):
                for i in range(off,n-10,10):
                    if b["regime_trend"].iat[i]!="rising" or b["regime_agitation"].iat[i]!="calm" or i<60: continue
                    rr=r1[i-19:i+1]
                    rows.append(dict(off=off,coin=coin,w=w,yr=ts.iat[i].year,day=ts.iat[i].normalize().value,
                        fwd=c[i+10]/c[i]-1,vol20=np.nanstd(rr),vol60=np.nanstd(r1[i-59:i+1]),
                        ret20=c[i]/c[i-20]-1,upshare=np.mean(rr>0),
                        dist_hi=c[i]/np.max(h[i-19:i+1])-1))
    d=pd.DataFrame(rows); d["ex"]=d["fwd"]-d["coin"].map(coin_all)
    d["vratio"]=d["vol20"]/d["vol60"]
    d["eff"]=d["ret20"]/(d["vol20"]*np.sqrt(20))
    out={"n_all_offsets":len(d)}
    res=[]
    for off,x in d.groupby("off"):
        x=x.dropna()
        r=dict(off=off,n=len(x),days=x["day"].nunique())
        for f in ["vol20","vratio","eff","dist_hi","upshare"]:
            r[f+"_t"]=round(clt(x,f,[f])[1],2)
        r["vol20|ret20_t"]=round(clt(x,"vol20",["vol20","ret20"])[1],2)
        r["vratio|ret20_t"]=round(clt(x,"vratio",["vratio","ret20"])[1],2)
        res.append(r)
    out["by_offset"]=pd.DataFrame(res).set_index("off")
    x=d.dropna().copy()
    x["vr_terc"]=x.groupby("coin")["vratio"].transform(lambda s: pd.qcut(s.rank(method="first"),3,labels=False) if len(s)>=3 else np.nan)
    out["vratio_tercile_within_coin"]=x.groupby("vr_terc")["ex"].agg(["mean","count"]).round(4)
    x["v_terc"]=x.groupby("coin")["vol20"].transform(lambda s: pd.qcut(s.rank(method="first"),3,labels=False) if len(s)>=3 else np.nan)
    out["vol20_tercile_within_coin"]=x.groupby("v_terc")["ex"].agg(["mean","count"]).round(4)
    out["vratio_low_minus_high_by_coin"]=x.groupby("coin").apply(lambda g: g[g.vr_terc==0]["ex"].mean()-g[g.vr_terc==2]["ex"].mean()).round(4)
    out["vratio_low_minus_high_by_year"]=x.groupby("yr").apply(lambda g: g[g.vr_terc==0]["ex"].mean()-g[g.vr_terc==2]["ex"].mean()).round(4)
    return out
