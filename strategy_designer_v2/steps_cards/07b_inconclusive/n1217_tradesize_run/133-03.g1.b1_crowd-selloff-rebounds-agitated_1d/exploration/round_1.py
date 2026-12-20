def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=[1,2,3,5]
    rows=[]
    drift={}
    for coin,wins in data["bars"].items():
        for h in H:
            rs=[]
            for w,df in wins.items():
                c=df["close"].values
                idx=np.arange(0,len(c)-h,h)
                rs+=list(c[idx+h]/c[idx]-1)
            drift[(coin,h)]=(np.mean(rs),np.std(rs,ddof=1))
        for w,df in wins.items():
            df=df.reset_index(drop=True)
            f=df["forecast"].fillna(0).values
            c=df["close"].values
            ag=df["regime_agitation"].values
            tr=df["regime_trend"].values
            ts=pd.to_datetime(df["timestamp"])
            prev=np.r_[0,f[:-1]]
            used=set()
            for i in range(len(df)):
                if ag[i]!="agitated" or f[i]<2 or prev[i]>=f[i]-1.999: continue
                cell=i//2
                if cell in used: continue
                used.add(cell)
                r={"coin":coin,"w":w,"year":ts[i].year,"trend":tr[i],"f":f[i],"day":ts[i].floor("D")}
                for h in H:
                    if i+h<len(c):
                        m,s=drift[(coin,h)]
                        r[f"u{h}"]=c[i+h]/c[i]-1-m
                        r[f"s{h}"]=(c[i+h]/c[i]-1-m)/s
                rows.append(r)
    d=pd.DataFrame(rows)
    def summ(g):
        x=g["u2"].dropna()
        t=x.mean()/(x.std(ddof=1)/np.sqrt(len(x))) if len(x)>2 else np.nan
        return pd.Series({"n":len(x),"mean_u2":x.mean(),"t":t,"median":x.median(),"share_pos":(x>0).mean()})
    out={}
    out["overall_by_h"]=pd.DataFrame({h:[d[f"u{h}"].count(),d[f"u{h}"].mean(),d[f"u{h}"].mean()/(d[f"u{h}"].std()/np.sqrt(d[f"u{h}"].count())),d[f"s{h}"].mean()] for h in H},index=["n","mean","t","strength"])
    out["by_coin"]=d.groupby("coin").apply(summ)
    out["by_window"]=d.groupby("w").apply(summ)
    out["by_year"]=d.groupby("year").apply(summ)
    out["by_trend"]=d.groupby("trend").apply(summ)
    d["fq"]=pd.qcut(d["f"],4,labels=False,duplicates="drop")
    out["by_forecast_quartile"]=d.groupby("fq").apply(summ)
    out["f_quartile_edges"]=pd.Series(d["f"].quantile([0,.25,.5,.75,1]).values)
    x=d.dropna(subset=["u2"])
    sl=stats.linregress(x["f"],x["u2"])
    out["slope"]=pd.Series({"slope":sl.slope,"t":sl.slope/sl.stderr,"spearman":stats.spearmanr(x["f"],x["u2"])[0]})
    x2=x[x["u2"].abs()<x["u2"].abs().quantile(.95)]
    sl2=stats.linregress(x2["f"],x2["u2"])
    out["slope_trim5pct"]=pd.Series({"slope":sl2.slope,"t":sl2.slope/sl2.stderr,"n":len(x2),"mean":x2["u2"].mean()})
    out["top5_share_of_sum"]=float(x["u2"].sort_values(ascending=False).head(int(len(x)*.05)).sum()/x["u2"].sum())
    return out
