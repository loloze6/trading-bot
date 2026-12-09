def explore(data):
    import pandas as pd, numpy as np, json, ast
    from scipy import stats
    rows=[]
    for coin,wins in data["bars"].items():
        allret={5:[],10:[],20:[]}
        recs=[]
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"].values.astype(float); n=len(c)
            # fall age: consecutive closes under 200 SMA recomputed from prices is not available (window history); use debug
            def comp(x,key):
                try:
                    d=x if isinstance(x,dict) else (json.loads(x) if isinstance(x,str) else None)
                except Exception:
                    try: d=ast.literal_eval(x)
                    except Exception: d=None
                if not isinstance(d,dict): return np.nan
                v=d.get(key,{})
                if isinstance(v,dict): return v.get("last_history_value",np.nan)
                return np.nan
            age=b["debug_info.components"].apply(lambda x: comp(x,"fall_age")) if "debug_info.components" in b else pd.Series(np.nan,index=b.index)
            r10=b["debug_info.components"].apply(lambda x: comp(x,"rise10"))
            for h in (5,10,20):
                for i in range(0,n-h,h):
                    allret[h].append(c[i+h]/c[i]-1)
            for i in range(0,n-10,10):
                rec=dict(coin=coin,w=w,year=pd.Timestamp(b["timestamp"].iloc[i]).year,trend=b["regime_trend"].iloc[i],
                         ag=b["regime_agitation"].iloc[i],fc=b["forecast"].iloc[i],age=age.iloc[i],r10=r10.iloc[i],
                         past10=c[i]/c[i-10]-1 if i>=10 else np.nan,
                         f10=c[i+10]/c[i]-1, f5=c[i+5]/c[i]-1, f20=(c[i+20]/c[i]-1 if i+20<n else np.nan))
                recs.append(rec)
        dr={h:np.mean(v) for h,v in allret.items()}
        for r in recs:
            r["x10"]=r["f10"]-dr[10]; r["x5"]=r["f5"]-dr[5]; r["x20"]=r["f20"]-dr[20] if not np.isnan(r["f20"]) else np.nan
            rows.append(r)
    df=pd.DataFrame(rows)
    f=df[(df.trend=="falling")&(df.fc!=0)].copy()
    out={}
    out["n"]=pd.Series({"all":len(df),"falling":len(f),"age_nonnull":f.age.notna().sum(),"r10_nonnull":f.r10.notna().sum()})
    def sl(d,x,y):
        d=d[[x,y]].dropna()
        if len(d)<10: return pd.Series({"n":len(d)})
        r=stats.linregress(d[x],d[y]); return pd.Series({"n":len(d),"slope":r.slope,"t":r.slope/r.stderr})
    out["slopes_fc"]=pd.DataFrame({y:sl(f,"fc",y) for y in ["x5","x10","x20"]})
    out["slopes_past10"]=pd.DataFrame({y:sl(f,"past10",y) for y in ["x5","x10","x20"]})
    out["slopes_age"]=pd.DataFrame({y:sl(f,"age",y) for y in ["x5","x10","x20"]})
    f["agebin"]=pd.cut(-f.age,[0,40,60,90,121],include_lowest=True)
    f["pbin"]=pd.qcut(f.past10,4,labels=False)
    g=lambda d: pd.Series({"n":len(d),"mean_x10":d.x10.mean(),"t":d.x10.mean()/(d.x10.std()/np.sqrt(len(d))) if len(d)>2 else np.nan})
    out["by_age"]=f.groupby("agebin").apply(g)
    out["by_past10_q"]=f.groupby("pbin").apply(g)
    out["age_x_past"]=f.groupby(["agebin",f.past10>0]).apply(g)
    out["by_coin"]=f.groupby("coin").apply(lambda d: sl(d,"fc","x10"))
    out["by_year"]=f.groupby("year").apply(lambda d: sl(d,"fc","x10"))
    out["by_ag"]=f.groupby("ag").apply(lambda d: sl(d,"fc","x10"))
    out["by_fcsign"]=f.groupby(np.sign(f.fc)).apply(g)
    return out
