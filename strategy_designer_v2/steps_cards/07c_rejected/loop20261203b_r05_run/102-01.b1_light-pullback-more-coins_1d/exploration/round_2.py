def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out={}
    for h in [5,10]:
        rows=[]; drift={}
        for coin,ws in data["bars"].items():
            allr=[]
            for w,b in ws.items():
                b=b.reset_index(drop=True)
                c=b["close"].values; hi=b["high"].values; v=b["volume"].values; n=len(b)
                lr1=np.r_[np.nan,np.diff(np.log(c))]
                for i in range(0,n-h,h): allr.append(c[i+h]/c[i]-1)
                rc=((b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")).values
                for i in range(0,n,h):
                    if not rc[i] or i<20: continue
                    seg=hi[i-9:i+1]; j=i-9+int(np.argmax(seg)); k=i-j
                    sd=np.nanstd(lr1[i-19:i+1])
                    r={"coin":coin,"day":str(b["timestamp"].iloc[i])[:10],"k":k,
                       "depth":c[i]/hi[j]-1,"depthz":(c[i]/hi[j]-1)/(sd*np.sqrt(10)) if sd>0 else np.nan,
                       "ret10":c[i]/c[i-10]-1,"ret20":c[i]/c[i-20]-1,
                       "f":c[i+h]/c[i]-1 if i+h<n else np.nan}
                    if k>0:
                        adv=v[max(0,j-9):j+1].mean(); pb=v[j+1:i+1].mean()
                        r["lr"]=np.log(adv/pb) if adv>0 and pb>0 else np.nan
                    else: r["lr"]=np.nan
                    rows.append(r)
            drift[coin]=np.mean(allr)
        d=pd.DataFrame(rows).dropna(subset=["f"])
        d["x"]=d["f"]-d["coin"].map(drift)
        res={"n_all":len(d),"n_pullback":int((d.k>0).sum())}
        for col in ["depth","depthz","ret10","ret20","lr"]:
            dd=d.dropna(subset=[col])
            rho=stats.spearmanr(dd[col],dd["x"])[0]
            res[f"rho_{col}"]=rho
            res[f"rho_t_{col}"]=rho*np.sqrt((len(dd)-2)/(1-rho**2))
        # day-clustered t of top minus bottom tercile of depthz among all cases (incl at high)
        for col in ["depthz","ret10"]:
            q=pd.qcut(d[col],3,labels=["lo","mid","hi"])
            for lab in ["lo","mid","hi"]:
                g=d[q==lab]; s=g.groupby("day")["x"].apply(lambda z:(z-g["x"].mean()).sum())
                res[f"{col}_{lab}_mean"]=g["x"].mean(); res[f"{col}_{lab}_n"]=len(g)
                res[f"{col}_{lab}_t"]=g["x"].mean()/(np.sqrt((s**2).sum())/len(g))
            a=d[q=="hi"]["x"]; bb=d[q=="lo"]["x"]
            res[f"{col}_hi_minus_lo_welch"]=stats.ttest_ind(a,bb,equal_var=False)[0]
        at_high=d[d.k==0]["x"]; pbk=d[d.k>0]["x"]
        res["athigh_mean"]=at_high.mean(); res["athigh_n"]=len(at_high)
        res["pullback_mean"]=pbk.mean()
        out[f"h{h}"]=pd.Series(res).round(4)
        if h==10:
            dd=d.dropna(subset=["depthz"]).copy()
            dd["dq"]=pd.qcut(dd["depthz"],3,labels=["deep","mid","shallow"])
            out["h10_depth_by_coin"]=dd.pivot_table(index="coin",columns="dq",values="x",aggfunc="mean").round(4)
            out["h10_depth_by_year"]=dd.pivot_table(index=pd.to_datetime(dd["day"]).dt.year,columns="dq",values="x",aggfunc="mean").round(4)
    return out
