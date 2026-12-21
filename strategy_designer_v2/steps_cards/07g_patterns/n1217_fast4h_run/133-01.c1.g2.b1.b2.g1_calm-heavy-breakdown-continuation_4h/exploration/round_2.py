def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True).copy()
            if len(b)<40: continue
            c=b["close"];h=b["high"];l=b["low"];v=b["volume"]
            pl=l.shift(1).rolling(6).min(); ph=h.shift(1).rolling(6).max()
            vr=v/v.shift(1).rolling(30).mean()
            sd=c.pct_change().shift(1).rolling(30).std()
            ts=pd.to_datetime(b["timestamp"])
            for H in (3,6):
                fr=c.shift(-H)/c-1
                idx=np.arange(0,len(b),H)
                d=pd.DataFrame({"coin":coin,"w":w,"H":H,"fr":fr.iloc[idx].values,
                    "cd":((c-pl)/pl).iloc[idx].values,"cu":((c-ph)/ph).iloc[idx].values,
                    "vr":vr.iloc[idx].values,"sd":sd.iloc[idx].values,
                    "trend":b["regime_trend"].iloc[idx].values,"agit":b["regime_agitation"].iloc[idx].values,
                    "year":ts.dt.year.iloc[idx].values,"day":ts.dt.floor("D").iloc[idx].values})
                rows.append(d)
    A=pd.concat(rows).dropna(subset=["fr","cd","cu","vr"])
    A["drift"]=A.groupby(["coin","H"])["fr"].transform("mean")
    A["ex"]=A["fr"]-A["drift"]
    A["side"]=0
    A.loc[A.cu>0,"side"]=1
    A.loc[A.cd<0,"side"]=-1
    A["sex"]=A["ex"]*A["side"]; A["sfr"]=A["fr"]*A["side"]
    A["reg"]=A.trend.astype(str)+"_"+A.agit.astype(str)
    def stat(g,col="sex"):
        n=len(g); dev=(g[col]-g[col].mean()).groupby(g["day"]).sum(); G=len(dev)
        se=np.sqrt((dev**2).sum()*G/max(G-1,1))/n
        return pd.Series({"n":n,"days":G,"mean_%":100*g[col].mean(),"t":g[col].mean()/se if se>0 else np.nan,"tot_%":100*g["sfr"].mean()})
    out={}
    for H in (3,6):
        B=A[(A.H==H)&(A.side!=0)].copy()
        B["vq"]=B.groupby("side")["vr"].transform(lambda x: pd.qcut(x.rank(method="first"),5,labels=False))
        out[f"H{H}_side_x_volq_signed"]=B.groupby(["side","vq"]).apply(stat).round(3)
        top=B[B.vq==4]
        out[f"H{H}_topvol_by_side_regime"]=top.groupby(["side","reg"]).apply(stat).round(3).query("n>=40")
        out[f"H{H}_topvol_by_year"]=top.groupby("year").apply(stat).round(3)
        out[f"H{H}_topvol_by_coin"]=top.groupby("coin").apply(stat).round(3)
        # graded: spearman of log vr vs signed ex
        r,p=stats.spearmanr(np.log(B.vr),B.sex)
        out[f"H{H}_spearman_logvr_signedex"]=f"rho {r:.3f} p {p:.4f} n {len(B)}"
        # depth in sd units in top vol
        B["dep"]=np.where(B.side==1,B.cu,-B.cd)/B.sd
        tt=B[B.vq>=3].copy(); tt["dq"]=pd.qcut(tt.dep.rank(method="first"),3,labels=False)
        out[f"H{H}_heavy_by_depth_tercile"]=tt.groupby("dq").apply(stat).round(3)
    return out
