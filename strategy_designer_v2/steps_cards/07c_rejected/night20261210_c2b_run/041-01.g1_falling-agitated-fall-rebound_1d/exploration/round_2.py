def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"].astype(float)
            r=c.pct_change()
            sd=r.rolling(30,min_periods=20).std()
            d=pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(len(b)),"day":pd.to_datetime(b["timestamp"]).dt.floor("D"),
                            "year":pd.to_datetime(b["timestamp"]).dt.year,"z":r/sd,"fc":b["forecast"].astype(float),
                            "tr":b["regime_trend"],"ag":b["regime_agitation"]})
            for h in [1,3,5]:
                d[f"f{h}"]=c.shift(-h)/c-1
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    for h in [1,3,5]:
        g=D[D.pos%h==0]
        drift=g.groupby("coin")[f"f{h}"].mean()
        D[f"x{h}"]=D[f"f{h}"]-D.coin.map(drift)
    R=D[(D.tr=="falling")&(D.ag=="agitated")].copy()
    out={}
    def clus(df,xcol,ycol):
        df=df.dropna(subset=[xcol,ycol])
        if len(df)<10: return pd.Series({"n":len(df)})
        X=np.column_stack([np.ones(len(df)),df[xcol].values]);y=df[ycol].values
        XtX=np.linalg.inv(X.T@X);bb=XtX@X.T@y;e=y-X@bb
        S=np.zeros((2,2))
        for _,idx in df.groupby("day").indices.items():
            s=X[idx].T@e[idx];S+=np.outer(s,s)
        V=XtX@S@XtX
        return pd.Series({"n":len(df),"slope%":bb[1]*100,"t":bb[1]/np.sqrt(V[1,1])})
    res={}
    for h in [1,3,5]:
        F=R[(R.z<0)&(R.pos%h==0)].copy();F["fall"]=-F.z
        res[f"h{h}_all_falls"]=clus(F,"fall",f"x{h}")
        F["fallsq"]=F.fall.clip(lower=0.5)
        Fl=F[F.fall>=0.5]
        res[f"h{h}_falls_over_half_sd"]=clus(Fl,"fall",f"x{h}")
        A=R[R.pos%h==0].copy();A["nz"]=-A.z
        res[f"h{h}_all_days_minus_z"]=clus(A,"nz",f"x{h}")
    out["slopes_daycluster"]=pd.DataFrame(res).T.round(3)
    # recorded forecast vs my z
    P=R[R.fc>0]
    out["fc_pos_count"]=len(P)
    out["corr_fc_negz"]=float(np.corrcoef(P.fc,-P.z)[0,1]) if len(P)>5 else np.nan
    out["fc_quint_h1"]=P.groupby(pd.qcut(P.fc,4,duplicates="drop")).x1.agg(["count","mean"]).assign(mean=lambda s:s["mean"]*100).round(3)
    B=R[R.z<-0.8]
    out["bigfall_by_coin"]=B.groupby("coin")[["x1","x3"]].agg(["count","mean"]).round(4)
    out["bigfall_by_window_h3"]=B.groupby("w").x3.agg(["count","mean"]).round(4)
    out["bigfall_by_year_h3"]=B.groupby("year").x3.agg(["count","mean"]).round(4)
    S=R[R.z>0.8]
    out["bigrise_by_coin_h3"]=S.groupby("coin").x3.agg(["count","mean"]).round(4)
    return out
