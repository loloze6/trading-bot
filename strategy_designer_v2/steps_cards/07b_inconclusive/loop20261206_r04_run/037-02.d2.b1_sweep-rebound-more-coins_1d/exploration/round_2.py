def explore(data):
    import pandas as pd, numpy as np
    rows=[]; allret={}
    for coin,ws in data["bars"].items():
        rr=[]
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"]; pc=c.shift(1)
            rr.append(c.pct_change().dropna())
            fall=-(c/pc-1)*100
            rng=(b["high"]-b["low"])/pc*100
            df=pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(len(b)),"ts":pd.to_datetime(b["timestamp"]),"fall":fall,"rng":rng,
                "exc":rng-fall,"fc":b["forecast"],"tr":b["regime_trend"],"ag":b["regime_agitation"]})
            for h in [1,2,3,5]:
                df["f%d"%h]=c.shift(-h)/c-1
            rows.append(df)
        allret[coin]=pd.concat(rr).mean()
    d=pd.concat(rows,ignore_index=True)
    d["mu"]=d["coin"].map(allret)
    reg=d[(d.tr=="falling")&(d.ag=="agitated")].copy()
    def ct(sub,col,wcol=None):
        sub=sub.dropna(subset=[col])
        if len(sub)<5:
            return pd.Series({"n":float(len(sub)),"days":np.nan,"mean%":np.nan,"t":np.nan})
        wts=sub[wcol] if wcol else pd.Series(1.0,index=sub.index)
        m=(sub[col]*wts).sum()/wts.sum()
        g=(wts*(sub[col]-m)).groupby(sub.ts.dt.date).sum()
        G=len(g); se=np.sqrt((g**2).sum()*G/(G-1))/wts.sum()
        return pd.Series({"n":float(len(sub)),"days":float(G),"mean%":m*100,"t":m/se})
    cases=reg[(reg.fall>0)&(reg.fc>0)].copy()
    for h in [1,2,3,5]:
        cases["x%d"%h]=cases["f%d"%h]-h*cases["mu"]
    out={}
    # non-overlapping grid for 3-day horizon
    g3=cases[cases.pos%3==0]
    out["h3_grid_fcweighted"]=ct(g3,"x3","fc").to_frame().T
    g1=cases
    out["h1_grid_unweighted"]=ct(g1,"x1").to_frame().T
    cases["fq"]=pd.qcut(cases.fc.rank(method="first"),4,labels=False)
    out["fcq_h3_unweighted"]=pd.DataFrame({k:ct(s,"x3") for k,s in cases.groupby("fq")}).T
    out["fcq_h1_by_coin_top"]=pd.DataFrame({k:ct(s,"x1") for k,s in cases[cases.fq==3].groupby("coin")}).T
    # does excess range add beyond fall? regress x1 on fall and exc
    s=cases.dropna(subset=["x1"])
    X=np.column_stack([np.ones(len(s)),s.fall,s.exc]); y=s.x1.values*100
    beta,res,_,_=np.linalg.lstsq(X,y,rcond=None)
    e=y-X@beta; cov=np.linalg.inv(X.T@X)*(e@e)/(len(y)-3)
    out["ols_x1_on_fall_exc"]=pd.DataFrame({"coef":beta,"t":beta/np.sqrt(np.diag(cov))},index=["const","fall","exc"])
    cases["eq"]=pd.qcut(cases.exc.rank(method="first"),3,labels=False)
    cases["ft"]=pd.qcut(cases.fall.rank(method="first"),3,labels=False)
    out["exc_tercile_h1"]=pd.DataFrame({k:ct(s,"x1") for k,s in cases.groupby("eq")}).T
    out["fall_tercile_h1"]=pd.DataFrame({k:ct(s,"x1") for k,s in cases.groupby("ft")}).T
    out["fall_tercile_h3"]=pd.DataFrame({k:ct(s,"x3") for k,s in cases.groupby("ft")}).T
    out["share_up_next_day_by_fcq"]=cases.groupby("fq")["x1"].apply(lambda v:(v>0).mean())
    return out
