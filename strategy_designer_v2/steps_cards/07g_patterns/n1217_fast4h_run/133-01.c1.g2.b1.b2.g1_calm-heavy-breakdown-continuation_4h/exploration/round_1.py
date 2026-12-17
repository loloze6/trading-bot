def explore(data):
    import pandas as pd, numpy as np
    rows=[]
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True).copy()
            if len(b)<40: continue
            c=b["close"];h=b["high"];l=b["low"];v=b["volume"]
            pl=l.shift(1).rolling(6).min(); ph=h.shift(1).rolling(6).max()
            vr=v/v.shift(1).rolling(30).mean()
            atr=(c.pct_change().abs()).shift(1).rolling(30).mean()
            r1=c.pct_change()
            for H in (3,6):
                fr=c.shift(-H)/c-1
                idx=np.arange(0,len(b),H)
                d=pd.DataFrame({"coin":coin,"w":w,"H":H,"fr":fr.iloc[idx].values,
                    "pierce_dn":((l-pl)/pl).iloc[idx].values,"close_dn":((c-pl)/pl).iloc[idx].values,
                    "pierce_up":((h-ph)/ph).iloc[idx].values,"close_up":((c-ph)/ph).iloc[idx].values,
                    "vr":vr.iloc[idx].values,"r1z":(r1/atr).iloc[idx].values,
                    "trend":b["regime_trend"].iloc[idx].values,"agit":b["regime_agitation"].iloc[idx].values,
                    "hour":pd.to_datetime(b["timestamp"]).dt.hour.iloc[idx].values,
                    "day":pd.to_datetime(b["timestamp"]).dt.floor("D").iloc[idx].values})
                rows.append(d)
    A=pd.concat(rows).dropna(subset=["fr","pierce_dn","pierce_up"])
    A["drift"]=A.groupby(["coin","H"])["fr"].transform("mean")
    A["ex"]=A["fr"]-A["drift"]
    def sit(r):
        pass
    A["s"]="none"
    A.loc[(A.pierce_dn<0)&(A.close_dn>=0),"s"]="sweep_low_reclaim"
    A.loc[A.close_dn<0,"s"]="close_below_low"
    A.loc[(A.pierce_up>0)&(A.close_up<=0),"s"]="sweep_high_reclaim"
    A.loc[A.close_up>0,"s"]="close_above_high"
    A["reg"]=A.trend.astype(str)+"_"+A.agit.astype(str)
    def stat(g):
        s=g.groupby("day")["ex"].sum(); n=len(g); G=len(s)
        se=np.sqrt((s-s.mean()*0).pow(2).sum()*G/(G-1))/n if G>1 else np.nan
        # cluster se of mean of ex around mean
        dev=(g["ex"]-g["ex"].mean()).groupby(g["day"]).sum()
        se=np.sqrt((dev**2).sum()*G/max(G-1,1))/n
        return pd.Series({"n":n,"days":G,"mean_ex_%":100*g.ex.mean(),"t":g.ex.mean()/se if se>0 else np.nan,"mean_tot_%":100*g.fr.mean()})
    out={}
    for H in (3,6):
        B=A[A.H==H]
        out[f"H{H}_by_situation"]=B.groupby("s").apply(stat).round(3)
        out[f"H{H}_sit_x_regime"]=B[B.s!="none"].groupby(["s","reg"]).apply(stat).round(3).query("n>=100")
    B=A[A.H==3]
    for s in ["sweep_low_reclaim","close_below_low","sweep_high_reclaim","close_above_high"]:
        g=B[B.s==s].copy()
        g["vq"]=pd.qcut(g.vr.rank(method="first"),4,labels=False)
        out[f"{s}_by_volume_q"]=g.groupby("vq").apply(stat).round(3)
    out["all_bars_by_r1z_q"]=B.assign(q=pd.qcut(B.r1z.rank(method="first"),10,labels=False)).groupby("q").apply(stat).round(3)
    out["all_bars_by_hour"]=B.groupby("hour").apply(stat).round(3)
    return out
