def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=[1,3,5,10]
    rows=[]
    drift={}
    for coin,ws in data["bars"].items():
        allr={h:[] for h in H}
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].values; hi=b["high"].values; v=b["volume"].values; n=len(b)
            for h in H:
                for i in range(0,n-h,h):
                    allr[h].append(c[i+h]/c[i]-1)
            rc=(b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")
            for i in range(0,n,5):
                if not rc.iloc[i] or i<20: continue
                seg=hi[i-9:i+1]; j=i-9+int(np.argmax(seg)); k=i-j
                if k==0: continue
                adv=v[max(0,j-9):j+1].mean(); pb=v[j+1:i+1].mean()
                if adv<=0 or pb<=0: continue
                r={"coin":coin,"win":w,"t":b["timestamp"].iloc[i],"lr":np.log(adv/pb),"depth":c[i]/hi[j]-1,"k":k,
                   "ret10":c[i]/c[i-10]-1}
                for h in H:
                    r[f"f{h}"]=c[i+h]/c[i]-1 if i+h<n else np.nan
                rows.append(r)
        drift[coin]={h:np.mean(allr[h]) for h in H}
    d=pd.DataFrame(rows)
    for h in H:
        d[f"x{h}"]=d[f"f{h}"]-d["coin"].map(lambda c:drift[c][h])
    d["lrq"]=pd.qcut(d["lr"],3,labels=["heavy","mid","light"])
    d["dq"]=pd.qcut(d["depth"],3,labels=["deep","mid","shallow"])
    out={}
    out["n_cases"]=len(d)
    out["by_vol_tercile"]=d.groupby("lrq")[[f"x{h}" for h in H]+["depth"]].agg(["mean","count"]).round(4)
    out["by_depth_tercile"]=d.groupby("dq")[[f"x{h}" for h in H]].mean().round(4)
    out["vol_x_depth_x5"]=d.pivot_table(index="dq",columns="lrq",values="x5",aggfunc="mean").round(4)
    sp={}
    for h in H:
        dd=d.dropna(subset=[f"x{h}"])
        sp[f"spearman_lr_x{h}"]=stats.spearmanr(dd["lr"],dd[f"x{h}"])[0]
        sp[f"spearman_depth_x{h}"]=stats.spearmanr(dd["depth"],dd[f"x{h}"])[0]
        sp[f"mean_x{h}"]=dd[f"x{h}"].mean(); sp[f"t_x{h}"]=stats.ttest_1samp(dd[f"x{h}"],0)[0]
    out["corr"]=pd.Series(sp).round(4)
    out["by_coin"]=d.groupby("coin").apply(lambda g:pd.Series({"n":len(g),"x5":g["x5"].mean(),
        "rho_lr_x5":stats.spearmanr(g["lr"],g["x5"],nan_policy="omit")[0]})).round(4)
    out["by_year"]=d.groupby(pd.to_datetime(d["t"]).dt.year).apply(lambda g:pd.Series({"n":len(g),"x5":g["x5"].mean(),
        "rho_lr_x5":stats.spearmanr(g["lr"],g["x5"],nan_policy="omit")[0]})).round(4)
    out["by_k"]=d.groupby(pd.cut(d["k"],[0,2,5,9]))[["x5","x10","lr"]].agg(["mean","count"]).round(4)
    return out
