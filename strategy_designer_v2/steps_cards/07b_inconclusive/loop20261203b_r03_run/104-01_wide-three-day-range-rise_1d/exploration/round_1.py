def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=[1,3,5,10]
    rows=[]
    drift={}
    for coin,wins in data["bars"].items():
        allr={h:[] for h in H}
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"].values; hi=b["high"].values; lo=b["low"].values
            rng=pd.Series(hi-lo)
            r3=pd.Series(hi).rolling(3).max()-pd.Series(lo).rolling(3).min()
            base=rng.rolling(20).mean()
            ratio=(r3/base).values
            r1=(rng/base).values
            ret3=pd.Series(c).pct_change(3).values
            n=len(b)
            for h in H:
                for i in range(0,n-h,h):
                    allr[h].append(c[i+h]/c[i]-1)
            for i in range(0,n-5,5):
                d={"coin":coin,"w":w,"year":pd.Timestamp(b["timestamp"].iloc[i]).year,
                   "fc":b["forecast"].iloc[i],"ratio":ratio[i],"r1":r1[i],"ret3":ret3[i],
                   "reg":(b["regime_trend"].iloc[i]=="rising")&(b["regime_agitation"].iloc[i]=="agitated")}
                for h in H:
                    d[f"f{h}"]=c[i+h]/c[i]-1 if i+h<n else np.nan
                rows.append(d)
        drift[coin]={h:np.mean(allr[h]) for h in H}
    df=pd.DataFrame(rows)
    for h in H:
        df[f"x{h}"]=df[f"f{h}"]-df["coin"].map(lambda k:drift[k][h])
    R=df[df.reg].dropna(subset=["fc","ratio"]).copy()
    out={}
    out["n_by_coin"]=R.groupby("coin").size()
    med=R.fc.median(); R["up"]=R.fc>med
    def welch(g,col):
        a=g[g.up][col].dropna(); b=g[~g.up][col].dropna()
        if len(a)<3 or len(b)<3: return pd.Series({"diff":np.nan,"t":np.nan,"nu":len(a),"nl":len(b)})
        return pd.Series({"diff":a.mean()-b.mean(),"t":stats.ttest_ind(a,b,equal_var=False).statistic,"nu":len(a),"nl":len(b)})
    out["split_by_h"]=pd.DataFrame({h:welch(R,f"x{h}") for h in H}).T
    out["split_by_coin_x5"]=R.groupby("coin").apply(lambda g:welch(g,"x5"))
    out["split_by_year_x5"]=R.groupby("year").apply(lambda g:welch(g,"x5"))
    R["q"]=pd.qcut(R.ratio,5,labels=False)
    out["ratio_quintile"]=R.groupby("q").agg(ratio=("ratio","mean"),x1=("x1","mean"),x3=("x3","mean"),x5=("x5","mean"),x10=("x10","mean"),n=("x5","size"))
    R["dir"]=np.where(R.ret3>0,"up3","down3")
    R["hiR"]=R.ratio>R.ratio.median()
    out["dir_x_wide"]=R.groupby(["dir","hiR"]).agg(x5=("x5","mean"),x10=("x10","mean"),n=("x5","size"))
    out["spearman"]=pd.Series({f"ratio_x{h}":stats.spearmanr(R.ratio,R[f"x{h}"],nan_policy="omit")[0] for h in H}|{"r1_x5":stats.spearmanr(R.r1,R.x5,nan_policy="omit")[0],"fc_ratio":stats.spearmanr(R.fc,R.ratio)[0]})
    import statsmodels
    return out
