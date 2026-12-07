def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out={}
    for H in [2,5,10]:
        rows=[]
        for coin,ws in data["bars"].items():
            allr=[]
            for w,b in ws.items():
                c=b["close"].values
                idx=np.arange(0,len(c)-H,H)
                allr+=list(c[idx+H]/c[idx]-1)
            dr=np.mean(allr) if allr else 0
            for w,b in ws.items():
                b=b.reset_index(drop=True)
                c=b["close"]; r=c.pct_change(); sd=r.rolling(20).std().shift(1)
                z=r/sd
                # sharp fall in last 10 days: min z over last 10 days <= -2
                fallday=pd.Series(np.nan,index=b.index); pre=pd.Series(np.nan,index=b.index); depth=pd.Series(np.nan,index=b.index)
                for i in range(len(b)):
                    for j in range(i,max(i-10,0),-1):
                        if z.iloc[j]<=-2:
                            fallday.iloc[i]=i-j; pre.iloc[i]=c.iloc[j-1]; depth.iloc[i]=-z.iloc[j]; break
                f=pd.DataFrame({"age":fallday,"rec":c>=pre,"depth":depth,
                                "gap":(c/pre-1)/sd,
                                "rangez":(b["high"]/b["low"]-1)/sd,
                                "dhi20":(c/c.rolling(20).max()-1)/sd})
                f["fwd"]=c.shift(-H)/c-1-dr
                f["reg"]=(b["regime_trend"]=="rising")&(b["regime_agitation"]=="agitated")
                f["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
                f=f.iloc[np.arange(0,len(f),H)]
                rows.append(f)
        D=pd.concat(rows).dropna(subset=["fwd"]); R=D[D.reg]
        A=R.dropna(subset=["age"])
        g=A.groupby("rec").fwd.agg(["count","mean","std"]); g["t"]=g["mean"]/(g["std"]/np.sqrt(g["count"]))
        out[f"H{H}_after_fall_recovered_vs_not"]=g.round(4)
        Rc=A[A.rec]
        if len(Rc)>5:
            out[f"H{H}_recovered_spearman_age"]=round(stats.spearmanr(Rc.age,Rc.fwd).correlation,3)
        out[f"H{H}_no_fall_mean"]=round(R[R.age.isna()].fwd.mean(),4)
        if len(A)>10:
            out[f"H{H}_afterfall_spearman_gap"]=str(np.round(stats.spearmanr(A.gap,A.fwd),3))
        for col in ["rangez","dhi20"]:
            x=R.dropna(subset=[col]); rho=stats.spearmanr(x[col],x.fwd)
            q=pd.qcut(x[col],3,labels=False,duplicates="drop")
            gg=x.groupby(q).fwd.agg(["count","mean","std"]); gg["t"]=gg["mean"]/(gg["std"]/np.sqrt(gg["count"]))
            gg.loc["rho"]=[len(x),rho.correlation,np.nan,rho.pvalue]
            out[f"H{H}_{col}"]=gg.round(4)
    return out
