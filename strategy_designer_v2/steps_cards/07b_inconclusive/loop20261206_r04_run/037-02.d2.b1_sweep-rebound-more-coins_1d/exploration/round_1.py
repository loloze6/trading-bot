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
            df=pd.DataFrame({"coin":coin,"ts":pd.to_datetime(b["timestamp"]),"fall":fall,"rng":rng,
                "exc":rng-fall,"fc":b["forecast"],"tr":b["regime_trend"],"ag":b["regime_agitation"]})
            for h in [1,2,3,5]:
                df["f%d"%h]=c.shift(-h)/c-1
            df["rngrel"]=rng/rng.rolling(20).mean().shift(1)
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
    out["horizons_fcweighted"]=pd.DataFrame({h:ct(cases,"x%d"%h,"fc") for h in [1,2,3,5]}).T
    out["by_coin"]=pd.DataFrame({k:ct(s,"x1","fc") for k,s in cases.groupby("coin")}).T
    out["by_year"]=pd.DataFrame({k:ct(s,"x1","fc") for k,s in cases.groupby(cases.ts.dt.year)}).T
    cases["fq"]=pd.qcut(cases.fc.rank(method="first"),4,labels=False)
    out["fc_quartile_unweighted"]=pd.DataFrame({k:ct(s,"x1") for k,s in cases.groupby("fq")}).T
    fd=reg[reg.fall>0].copy(); fd["x1"]=fd["f1"]-fd["mu"]
    fd["ft"]=pd.qcut(fd.fall.rank(method="first"),3,labels=False)
    fd2=fd.dropna(subset=["rngrel"]).copy()
    fd2["rt"]=pd.qcut(fd2.rngrel.rank(method="first"),3,labels=False)
    out["fallT_x_rangeRelT"]=pd.DataFrame({str(k):ct(s,"x1") for k,s in fd2.groupby(["ft","rt"])}).T
    out["fallT_only"]=pd.DataFrame({k:ct(s,"x1") for k,s in fd.groupby("ft")}).T
    out["all_falls_in_regime"]=ct(fd,"x1").to_frame().T
    out["n_cases"]=len(cases)
    return out
