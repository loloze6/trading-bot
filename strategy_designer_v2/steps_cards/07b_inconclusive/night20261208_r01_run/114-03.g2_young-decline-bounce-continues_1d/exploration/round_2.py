def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    colinfo=None
    for coin,wins in data["bars"].items():
        allret={5:[],10:[],20:[]}
        recs=[]
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            if colinfo is None:
                colinfo=[c for c in b.columns if "components" in c][:12]
            c=b["close"].values.astype(float); n=len(c)
            agecol=[k for k in b.columns if "fall_age" in k and "last_history" in k]
            r10col=[k for k in b.columns if "rise10" in k and "last_history" in k]
            age=b[agecol[0]] if agecol else pd.Series(np.nan,index=b.index)
            fl=(b["regime_trend"]=="falling").values
            run=np.zeros(n); cnt=0
            for i in range(n):
                cnt=cnt+1 if fl[i] else 0; run[i]=cnt
            for h in (5,10,20):
                for i in range(0,n-h,h):
                    allret[h].append(c[i+h]/c[i]-1)
            for i in range(0,n-10,10):
                recs.append(dict(coin=coin,w=w,year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                    trend=b["regime_trend"].iloc[i],ag=b["regime_agitation"].iloc[i],fc=b["forecast"].iloc[i],
                    age=age.iloc[i],run=run[i],past10=(c[i]/c[i-10]-1 if i>=10 else np.nan),
                    f10=c[i+10]/c[i]-1,f5=c[i+5]/c[i]-1,f20=(c[i+20]/c[i]-1 if i+20<n else np.nan)))
        dr={h:np.mean(v) for h,v in allret.items()}
        for r in recs:
            r["x10"]=r["f10"]-dr[10]; r["x5"]=r["f5"]-dr[5]; r["x20"]=r["f20"]-dr[20]
            rows.append(r)
    df=pd.DataFrame(rows)
    df["age"]=pd.to_numeric(df["age"],errors="coerce")
    f=df[(df.trend=="falling")&(df.fc!=0)].copy()
    out={"component_cols":pd.Series(colinfo if colinfo else ["none"])}
    out["n"]=pd.Series({"all":len(df),"falling":len(f),"age_nonnull":int(f.age.notna().sum())})
    def sl(d,x,y):
        d=d[[x,y]].dropna()
        if len(d)<10: return pd.Series({"n":len(d),"slope":np.nan,"t":np.nan})
        r=stats.linregress(d[x],d[y]); return pd.Series({"n":len(d),"slope":r.slope,"t":r.slope/r.stderr})
    out["slopes"]=pd.DataFrame({(x,y):sl(f,x,y) for x in ["fc","past10","run","age"] for y in ["x5","x10","x20"]}).T
    g=lambda d: pd.Series({"n":len(d),"mean_x10":d.x10.mean(),"t":d.x10.mean()/(d.x10.std()/np.sqrt(len(d))) if len(d)>2 else np.nan,
                           "mean_x20":d.x20.mean()})
    f["runbin"]=pd.cut(f.run,[0,40,70,120,200,2000])
    f["pq"]=pd.qcut(f.past10,4,labels=["q1low","q2","q3","q4high"])
    f["fcq"]=pd.qcut(f.fc,5,labels=False,duplicates="drop")
    out["by_run"]=f.groupby("runbin").apply(g)
    out["by_past10_q"]=f.groupby("pq").apply(g)
    out["by_fc_quint"]=f.groupby("fcq").apply(g)
    out["run_x_past"]=f.groupby(["runbin",f.past10>0]).apply(g)
    out["by_coin"]=f.groupby("coin").apply(lambda d: sl(d,"fc","x10"))
    out["by_year"]=f.groupby("year").apply(lambda d: sl(d,"fc","x10"))
    out["by_ag"]=f.groupby("ag").apply(lambda d: sl(d,"fc","x10"))
    out["by_ag_mean"]=f.groupby(["ag",np.sign(f.fc)]).apply(g)
    out["by_fcsign"]=f.groupby(np.sign(f.fc)).apply(g)
    return out
