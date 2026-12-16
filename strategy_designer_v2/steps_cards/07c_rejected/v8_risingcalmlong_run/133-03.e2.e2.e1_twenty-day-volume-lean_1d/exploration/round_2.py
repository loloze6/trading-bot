def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"].values
            up=(b["close"]>b["close"].shift(1)); dn=(b["close"]<b["close"].shift(1))
            vu=(b["volume"].where(up)).rolling(20,min_periods=5).mean()
            vd=(b["volume"].where(dn)).rolling(20,min_periods=5).mean()
            lean=np.log(vu/vd)
            dev=lean-lean.shift(1).rolling(60,min_periods=30).mean()
            r20=b["close"]/b["close"].shift(20)-1
            r5p=b["close"]/b["close"].shift(5)-1
            upshare=up.astype(float).rolling(20).mean()
            rc=(b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")
            for h in (5,10):
                for i in range(0,len(b)-h,h):
                    rows.append(dict(coin=coin,w=w,h=h,rc=rc[i],fc=b["forecast"][i],lean=lean[i],dev=dev[i],
                        r20=r20[i],r5p=r5p[i],ups=upshare[i],ret=c[i+h]/c[i]-1,day=str(b["timestamp"][i])[:10]))
    d=pd.DataFrame(rows)
    d["drift"]=d.groupby(["coin","h"])["ret"].transform("mean")
    d["ex"]=d["ret"]-d["drift"]
    sd=d.groupby(["coin","h"])["ret"].transform("std")
    d["exs"]=d["ex"]/sd
    r=d[d.rc]
    def ols(x,ys,cols):
        x=x.dropna(subset=cols+[ys])
        X=np.column_stack([np.ones(len(x))]+[(x[c]-x[c].mean())/x[c].std() for c in cols]); y=x[ys].values
        beta=np.linalg.lstsq(X,y,rcond=None)[0]; e=y-X@beta
        XtXi=np.linalg.inv(X.T@X); g=x["day"].values
        meat=np.zeros((X.shape[1],X.shape[1]))
        for k in np.unique(g):
            m=g==k; s=(X[m]*e[m,None]).sum(0); meat+=np.outer(s,s)
        G=len(np.unique(g)); n=len(y); p=X.shape[1]
        V=XtXi@meat@XtXi*G/(G-1)*(n-1)/(n-p)
        return pd.Series(np.r_[beta/np.sqrt(np.diag(V)),n,G],index=["t_const"]+["t_"+c for c in cols]+["n","days"])
    out={}
    for h in (5,10):
        x=r[r.h==h]
        out[f"h{h} t: dev alone (all rc)"]=ols(x,"exs",["dev"])
        out[f"h{h} t: lean alone"]=ols(x,"exs",["lean"])
        out[f"h{h} t: r20 alone"]=ols(x,"exs",["r20"])
        out[f"h{h} t: ups alone"]=ols(x,"exs",["ups"])
        out[f"h{h} t: dev + r20"]=ols(x,"exs",["dev","r20"])
        out[f"h{h} t: lean + r20"]=ols(x,"exs",["lean","r20"])
        out[f"h{h} t: lean + r20 + ups"]=ols(x,"exs",["lean","r20","ups"])
    x=r[r.h==5].dropna(subset=["dev","r20"]).copy()
    x["qd"]=pd.qcut(x["dev"],3,labels=False); x["qr"]=pd.qcut(x["r20"],3,labels=False)
    out["h5 mean ex dev tercile x r20 tercile"]=x.pivot_table(index="qd",columns="qr",values="ex",aggfunc="mean")
    out["h5 n dev x r20"]=x.pivot_table(index="qd",columns="qr",values="ex",aggfunc="count")
    x=r[r.h==5].dropna(subset=["dev"]).copy()
    x["half"]=np.where(x["w"].str[1:].astype(int)<=9,"w1-9","w10-18")
    x["q"]=pd.qcut(x["dev"],3,labels=False)
    out["h5 dev tercile by half"]=x.pivot_table(index="q",columns="half",values="ex",aggfunc=["mean","count"])
    x["big"]=x["coin"].isin(["BTCUSD","ETHUSD"])
    out["h5 dev tercile big vs alt"]=x.pivot_table(index="q",columns="big",values="ex",aggfunc=["mean","count"])
    return out
