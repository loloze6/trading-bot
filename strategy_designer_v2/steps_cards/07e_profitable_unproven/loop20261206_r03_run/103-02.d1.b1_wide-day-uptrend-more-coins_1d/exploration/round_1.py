def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, ws in data["days"].items():
        allr = []
        for w, d in ws.items():
            allr.append(d["coin_return"].dropna())
        mu = pd.concat(allr).mean() if allr else np.nan
        for w, d in ws.items():
            b = data["bars"][coin][w].copy()
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            last = b.groupby("day").last()
            dd = d.copy()
            dd["day"] = pd.to_datetime(dd["day"]).dt.floor("D")
            dd = dd.set_index("day").join(last[["postRebalance_current_allocation","regime_trend","regime_agitation","forecast"]], how="left")
            dd["pos_prev"] = dd["postRebalance_current_allocation"].shift(1)
            dd["reg_prev"] = (dd["regime_trend"].shift(1)=="rising")&(dd["regime_agitation"].shift(1)=="agitated")
            dd["coin"]=coin; dd["window"]=w; dd["mu"]=mu
            dd["year"]=dd.index.year
            rows.append(dd.reset_index())
    D = pd.concat(rows)
    R = D[D["reg_prev"] & D["book_return"].notna()].copy()
    R["mkt"] = R["pos_prev"].fillna(0)*R["mu"]
    R["timing"] = R["pos_prev"].fillna(0)*(R["coin_return"]-R["mu"])
    day = R.groupby(["window","day"])[["book_return","mkt","timing","coin_return"]].mean()
    out["book decomposition (daily bps, mean over regime days)"] = (day.mean()*1e4).round(2)
    out["n regime days"] = len(day)
    out["t timing"] = float(day["timing"].mean()/day["timing"].std()*np.sqrt(len(day)))
    out["by coin"] = R.groupby("coin").agg(n=("book_return","size"), book_bps=("book_return",lambda x: x.mean()*1e4), mkt_bps=("mkt",lambda x:x.mean()*1e4), timing_bps=("timing",lambda x:x.mean()*1e4), sum_book=("book_return","sum")).round(2)
    out["by year"] = R.groupby("year").agg(n=("book_return","size"), book_bps=("book_return",lambda x: x.mean()*1e4), timing_bps=("timing",lambda x:x.mean()*1e4), coin_bps=("coin_return",lambda x:x.mean()*1e4), sum_book=("book_return","sum")).round(2)
    out["by window"] = R.groupby("window").agg(n=("book_return","size"), sum_book=("book_return","sum"), timing_sum=("timing","sum")).round(3)
    # forward returns on grid by horizon vs forecast, active cases
    cases=[]
    for coin, ws in data["bars"].items():
        drifts={}
        for h in [1,3,5,10,20]:
            v=[]
            for w,b in ws.items():
                c=b["close"].values
                idx=np.arange(0,len(c)-h,h)
                v.append(c[idx+h]/c[idx]-1)
            drifts[h]=np.concatenate(v).mean() if v else np.nan
        for w,b in ws.items():
            c=b["close"].values; o=b["open"].values; hi=b["high"].values; lo=b["low"].values
            f=b["forecast"].values
            n=len(c)
            ts=pd.to_datetime(b["timestamp"]).values
            for i in range(0,n,5):
                if not (f[i]>0): continue
                r={"coin":coin,"window":w,"day":ts[i],"f":f[i],
                   "upclose": c[i]>c[i-1] if i>0 else np.nan,
                   "clv": (c[i]-lo[i])/(hi[i]-lo[i]) if hi[i]>lo[i] else np.nan,
                   "ret20": c[i]/c[i-20]-1 if i>=20 else np.nan,
                   "ret5b": c[i]/c[i-5]-1 if i>=5 else np.nan}
                for h in [1,3,5,10,20]:
                    r[f"x{h}"]= c[i+h]/c[i]-1-drifts[h] if i+h<n else np.nan
                    r[f"t{h}"]= c[i+h]/c[i]-1 if i+h<n else np.nan
                cases.append(r)
    C=pd.DataFrame(cases)
    out["n grid cases"]=len(C)
    hz={}
    for h in [1,3,5,10,20]:
        s=C[[f"x{h}","f"]].dropna()
        sl=stats.linregress(s["f"],s[f"x{h}"])
        hz[h]={"n":len(s),"mean_unusual_%":s[f"x{h}"].mean()*100,"mean_total_%":C[f"t{h}"].mean()*100,"t_mean":s[f"x{h}"].mean()/s[f"x{h}"].std()*np.sqrt(len(s)),"slope_t":sl.slope/sl.stderr}
    out["by horizon"]=pd.DataFrame(hz).T.round(3)
    C["fq"]=pd.qcut(C["f"],4,labels=False,duplicates="drop")
    out["by forecast quartile (5d)"]=C.groupby("fq").agg(n=("x5","count"),f=("f","mean"),x5=("x5","mean"),x10=("x10","mean"),x20=("x20","mean")).round(4)
    out["by upclose"]=C.groupby("upclose").agg(n=("x5","count"),x5=("x5","mean"),x10=("x10","mean"),x20=("x20","mean")).round(4)
    C["clvq"]=pd.qcut(C["clv"],3,labels=False,duplicates="drop")
    out["by close location tercile"]=C.groupby("clvq").agg(n=("x5","count"),x5=("x5","mean"),x10=("x10","mean"),x20=("x20","mean")).round(4)
    C["r20q"]=pd.qcut(C["ret20"],4,labels=False,duplicates="drop")
    out["by 20d return quartile"]=C.groupby("r20q").agg(n=("x5","count"),r20=("ret20","mean"),x5=("x5","mean"),x10=("x10","mean"),x20=("x20","mean")).round(4)
    C["r5q"]=pd.qcut(C["ret5b"],4,labels=False,duplicates="drop")
    out["by past 5d return quartile"]=C.groupby("r5q").agg(n=("x5","count"),r5=("ret5b","mean"),x5=("x5","mean"),x10=("x10","mean"),x20=("x20","mean")).round(4)
    return out
