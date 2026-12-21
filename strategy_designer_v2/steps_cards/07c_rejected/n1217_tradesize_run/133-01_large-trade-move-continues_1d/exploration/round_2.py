def explore(data):
    import numpy as np, pandas as pd
    H=[1,2,3,5]
    rows=[]; drift={}
    for coin,ws in data["bars"].items():
        for h in H:
            rr=[]
            for w,b in ws.items():
                c=b["close"].values
                for i in range(0,len(c)-h,h): rr.append(c[i+h]/c[i]-1)
            drift[(coin,h)]=np.mean(rr)
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            ats=b["volume"]/b["trade_count"].replace(0,np.nan)
            ex=ats/ats.shift(1).rolling(30,min_periods=20).mean()-1
            tc=b["trade_count"]/b["trade_count"].shift(1).rolling(30,min_periods=20).mean()-1
            mv=b["close"].pct_change()
            f=b["forecast"].fillna(0); fprev=f.shift(1).fillna(0)
            c=b["close"].values; n=len(b)
            eng=b.get("debug_info.components.ats_up.last_history_value")
            for i in range(n):
                d={"coin":coin,"w":w,"ex":ex.iloc[i],"tc":tc.iloc[i],"mv":mv.iloc[i],"f":f.iloc[i],
                   "newbet":(f.iloc[i]!=0 and (fprev.iloc[i]==0 or np.sign(fprev.iloc[i])!=np.sign(f.iloc[i]))),
                   "eng":(eng.iloc[i] if eng is not None else np.nan),
                   "trend":b["regime_trend"].iloc[i],"agit":b["regime_agitation"].iloc[i],
                   "year":pd.Timestamp(b["timestamp"].iloc[i]).year,"day":str(b["timestamp"].iloc[i])[:10]}
                for h in H:
                    d[f"r{h}"]=(c[i+h]/c[i]-1-drift[(coin,h)]) if (i+h<n and i%h==0) else np.nan
                rows.append(d)
    df=pd.DataFrame(rows)
    def summ(g,h,col):
        x=g[[col,"day"]].dropna()
        if len(x)<5: return pd.Series({"n":len(x),"mean%":np.nan,"t":np.nan})
        dd=x.groupby("day")[col].sum()
        t=x[col].mean()/(dd.std(ddof=1)*np.sqrt(len(dd))/len(x)) if len(dd)>1 else np.nan
        return pd.Series({"n":len(x),"mean%":100*x[col].mean(),"t":t})
    out={}
    # strategy's own bets
    bets=df[df.newbet].copy(); bets["side"]=np.sign(bets.f)
    for h in H: bets[f"d{h}"]=bets[f"r{h}"]*bets.side
    out["strategy new bets count by side"]=bets.side.value_counts()
    out["engine ats excess on long bets: quantiles"]=bets.loc[bets.side>0,"eng"].describe().round(3)
    out["my ex on new bets: quantiles"]=bets.ex.describe().round(3)
    tab=[]
    for h in H:
        s=bets.groupby("side").apply(lambda g:summ(g,h,f"d{h}")); s.columns=[f"{c}_{h}" for c in s.columns]; tab.append(s)
    out["strategy bets, dir return by side"]=pd.concat(tab,axis=1).round(3)
    out["strategy bets h5 by trend"]=bets.groupby("trend").apply(lambda g:summ(g,5,"d5")).round(3)
    out["strategy bets h5 by coin"]=bets.groupby("coin").apply(lambda g:summ(g,5,"d5")).round(3)
    # all days with a move: direction
    m=df.dropna(subset=["ex","tc","mv"]); m=m[m.mv!=0].copy(); m["dir"]=np.sign(m.mv)
    for h in H: m[f"d{h}"]=m[f"r{h}"]*m["dir"]
    m["crowd"]=m.tc - m.ex   # trade count surge plus ats shrink
    dn=m[m.dir<0].copy(); dn["cq"]=pd.qcut(dn.crowd,5,labels=False)
    tab=[]
    for h in H:
        s=dn.groupby("cq").apply(lambda g:summ(g,h,f"d{h}")); s.columns=[f"{c}_{h}" for c in s.columns]; tab.append(s)
    out["down days: dir return by crowd score quintile"]=pd.concat(tab,axis=1).round(3)
    out["down days crowd quintile mean score"]=dn.groupby("cq").crowd.mean().round(3)
    up=m[m.dir>0].copy(); up["cq"]=pd.qcut(up.crowd,5,labels=False)
    tab=[]
    for h in H:
        s=up.groupby("cq").apply(lambda g:summ(g,h,f"d{h}")); s.columns=[f"{c}_{h}" for c in s.columns]; tab.append(s)
    out["up days: dir return by crowd score quintile"]=pd.concat(tab,axis=1).round(3)
    top=dn[dn.cq==4]
    out["down days top crowd quintile h2 by coin"]=top.groupby("coin").apply(lambda g:summ(g,2,"d2")).round(3)
    out["down days top crowd quintile h2 by year"]=top.groupby("year").apply(lambda g:summ(g,2,"d2")).round(3)
    out["down days top crowd quintile h2 by trend"]=top.groupby("trend").apply(lambda g:summ(g,2,"d2")).round(3)
    out["down days top crowd quintile h2 by agit"]=top.groupby("agit").apply(lambda g:summ(g,2,"d2")).round(3)
    return out
