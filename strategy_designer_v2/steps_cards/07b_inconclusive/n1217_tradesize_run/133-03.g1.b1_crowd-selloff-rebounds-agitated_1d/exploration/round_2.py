def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=[1,2,3,5]
    rows=[]; drift={}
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
            ret=pd.Series(c).pct_change()
            vol=ret.rolling(30,min_periods=20).std().shift(1)
            tc=df["trade_count"].astype(float)
            sz=df["volume"].astype(float)/tc.replace(0,np.nan)
            cr=tc/tc.rolling(30,min_periods=20).mean().shift(1)
            srat=sz/sz.rolling(30,min_periods=20).mean().shift(1)
            zf=-(ret/vol)
            rawc=df.get("debug_info.components.crowd_fall.last_history_value")
            ag=df["regime_agitation"].values; tr=df["regime_trend"].values
            ts=pd.to_datetime(df["timestamp"])
            low=0.0; used=set()
            for i in range(len(df)):
                fi=f[i]
                if fi<=0: low=0.0; continue
                bet=(fi-low)>=2
                if bet: low=fi
                else: low=min(low,fi); continue
                if ag[i]!="agitated": continue
                cell=i//2
                if cell in used: continue
                used.add(cell)
                r={"coin":coin,"w":w,"year":ts[i].year,"trend":tr[i],"f":fi,
                   "zf":zf[i],"cj":cr[i]-1,"sd":1-srat[i],
                   "raw":(rawc.iloc[i] if rawc is not None else np.nan)}
                for h in H:
                    if i+h<len(c):
                        m,s=drift[(coin,h)]
                        r[f"u{h}"]=c[i+h]/c[i]-1-m
                rows.append(r)
    d=pd.DataFrame(rows)
    d["prod"]=d["zf"].clip(lower=0)*d["cj"].clip(lower=0)*d["sd"].clip(lower=0)
    def summ(g,col="u2"):
        x=g[col].dropna()
        t=x.mean()/(x.std(ddof=1)/np.sqrt(len(x))) if len(x)>2 else np.nan
        return pd.Series({"n":len(x),"mean":x.mean(),"t":t,"median":x.median(),"share_pos":(x>0).mean()})
    out={}
    out["n_cases"]=len(d)
    out["by_h"]=pd.DataFrame({h:summ(d,f"u{h}") for h in H})
    out["share_f_at_20"]=float((d["f"]>=19.99).mean())
    reg={}
    for v in ["f","raw","prod","zf","cj","sd"]:
        x=d[[v,"u2"]].dropna()
        x=x[np.isfinite(x[v])]
        if len(x)<10: continue
        sl=stats.linregress(x[v],x["u2"])
        reg[v]={"n":len(x),"slope_t":sl.slope/sl.stderr,"spearman":stats.spearmanr(x[v],x["u2"])[0]}
    out["slopes_u2"]=pd.DataFrame(reg).T
    for v in ["prod","zf","cj","sd"]:
        x=d.dropna(subset=[v,"u2"]).copy()
        x["q"]=pd.qcut(x[v].rank(method="first"),3,labels=["low","mid","high"])
        out[f"tercile_{v}"]=x.groupby("q").apply(summ)
    out["by_coin"]=d.groupby("coin").apply(summ)
    out["by_year"]=d.groupby("year").apply(summ)
    out["by_trend"]=d.groupby("trend").apply(summ)
    out["by_window"]=d.groupby("w").apply(summ)
    x=d["u2"].dropna()
    out["top5pct_share_of_sum"]=float(x.sort_values(ascending=False).head(max(1,int(len(x)*.05))).sum()/x.sum())
    return out
