def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=[1,2,5,10]
    rows=[]
    drift={}
    for coin,ws in data["bars"].items():
        for h in H:
            rr=[]
            for w,b in ws.items():
                c=b["close"].values
                for i in range(0,len(c)-h,h):
                    rr.append(c[i+h]/c[i]-1)
            drift[(coin,h)]=(np.mean(rr),np.std(rr,ddof=1))
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            if "trade_count" not in b: continue
            ats=b["volume"]/b["trade_count"].replace(0,np.nan)
            base=ats.shift(1).rolling(30,min_periods=20).mean()
            ex=ats/base-1
            tc=b["trade_count"]/b["trade_count"].shift(1).rolling(30,min_periods=20).mean()-1
            mv=b["close"].pct_change()
            c=b["close"].values
            n=len(b)
            for i in range(n):
                d={"coin":coin,"w":w,"i":i,"ex":ex.iloc[i],"tc":tc.iloc[i],"mv":mv.iloc[i],
                   "trend":b["regime_trend"].iloc[i],"agit":b["regime_agitation"].iloc[i],
                   "year":pd.Timestamp(b["timestamp"].iloc[i]).year,"day":str(b["timestamp"].iloc[i])[:10]}
                for h in H:
                    if i+h<n and i%h==0:
                        d[f"r{h}"]=c[i+h]/c[i]-1-drift[(coin,h)][0]
                    else: d[f"r{h}"]=np.nan
                rows.append(d)
    df=pd.DataFrame(rows).dropna(subset=["ex","mv"])
    df=df[df.mv!=0]
    df["dir"]=np.sign(df.mv)
    for h in H: df[f"d{h}"]=df[f"r{h}"]*df["dir"]
    def summ(g,h):
        x=g[f"d{h}"].dropna()
        if len(x)<5: return pd.Series({"n":len(x),"mean%":np.nan,"t":np.nan})
        dd=g.dropna(subset=[f"d{h}"]).groupby("day")[f"d{h}"].sum()
        t=x.mean()/ (dd.std(ddof=1)*np.sqrt(len(dd))/len(x)) if len(dd)>1 else np.nan
        return pd.Series({"n":len(x),"mean%":100*x.mean(),"t":t})
    out={}
    df["exbin"]=pd.cut(df.ex,[-1,-0.3,0,0.3,0.6,1.0,100])
    tab=[]
    for h in H:
        s=df.groupby("exbin").apply(lambda g:summ(g,h)); s.columns=[f"{c}_{h}" for c in s.columns]; tab.append(s)
    out["dir return by ats excess bin, horizons"]=pd.concat(tab,axis=1).round(3)
    big=df[df.ex>=1]
    tab=[]
    for h in H:
        s=big.groupby("dir").apply(lambda g:summ(g,h)); s.columns=[f"{c}_{h}" for c in s.columns]; tab.append(s)
    out["ex>=1 by side of move"]=pd.concat(tab,axis=1).round(3)
    out["ex>=1 by coin h5"]=big.groupby("coin").apply(lambda g:summ(g,5)).round(3)
    out["ex>=1 by trend h5"]=big.groupby("trend").apply(lambda g:summ(g,5)).round(3)
    out["ex>=1 by agit h5"]=big.groupby("agit").apply(lambda g:summ(g,5)).round(3)
    out["ex>=1 by year h5"]=big.groupby("year").apply(lambda g:summ(g,5)).round(3)
    big2=big.copy(); big2["mvq"]=pd.qcut(big2.mv.abs(),3,labels=False)
    out["ex>=1 by |move| tercile h5"]=big2.groupby("mvq").apply(lambda g:summ(g,5)).round(3)
    # crowd: trade count surge with shrinking ats
    crowd=df[(df.tc>=1)&(df.ex<0)]
    tab=[]
    for h in H:
        s=crowd.groupby("dir").apply(lambda g:summ(g,h)); s.columns=[f"{c}_{h}" for c in s.columns]; tab.append(s)
    out["crowd: tc surge & ats below norm, by side"]=pd.concat(tab,axis=1).round(3)
    df["tcbin"]=pd.cut(df.tc,[-1,0,0.5,1,2,100])
    tab=[]
    for h in [1,5]:
        s=df.groupby("tcbin").apply(lambda g:summ(g,h)); s.columns=[f"{c}_{h}" for c in s.columns]; tab.append(s)
    out["dir return by trade count surge bin"]=pd.concat(tab,axis=1).round(3)
    out["corr ex with abs move"]=float(df[["ex"]].assign(a=df.mv.abs()).corr().iloc[0,1])
    return out
