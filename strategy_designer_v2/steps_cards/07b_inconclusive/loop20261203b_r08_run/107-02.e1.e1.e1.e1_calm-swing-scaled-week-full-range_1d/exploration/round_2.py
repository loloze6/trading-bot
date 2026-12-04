import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].values; n=len(b)
            hist=b["debug_info.components.scaled_week.last_history_value"] if "debug_info.components.scaled_week.last_history_value" in b else pd.Series([np.nan]*n)
            post=b["debug_info.components.scaled_week.post_pipeline_value"] if "debug_info.components.scaled_week.post_pipeline_value" in b else pd.Series([np.nan]*n)
            r=pd.Series(c).pct_change()
            raw=(pd.Series(c)/pd.Series(c).shift(5)-1)/(r.rolling(20).std()*np.sqrt(5))
            for H in (5,10,20):
                for i in range(0,n-H,H):
                    rows.append(dict(coin=coin,w=w,H=H,yr=pd.Timestamp(b.loc[i,"timestamp"]).year,
                        day=pd.Timestamp(b.loc[i,"timestamp"]).normalize(),
                        fc=b.loc[i,"forecast"],hist=hist.iloc[i],post=post.iloc[i],raw20=raw.iloc[i],
                        rc=(b.loc[i,"regime_trend"]=="rising") and (b.loc[i,"regime_agitation"]=="calm"),
                        fr=c[i+H]/c[i]-1))
    df=pd.DataFrame(rows)
    df["ex"]=df["fr"]-df.groupby(["coin","H"])["fr"].transform("mean")
    rc=df[df.rc].copy()
    out={}
    def sl(d,x):
        d=d[[x,"ex"]].dropna()
        if len(d)<6: return pd.Series({"n":len(d)})
        s=stats.linregress(d[x],d["ex"])
        return pd.Series({"n":len(d),"slope":s.slope,"t":s.slope/s.stderr,"corr":s.rvalue})
    out["by_H_vars"]=pd.DataFrame({f"{H}_{x}":sl(rc[rc.H==H],x) for H in (5,10,20) for x in ("fc","hist","post","raw20")}).T
    r10=rc[rc.H==10].copy()
    out["corr_hist_fc"]=r10[["hist","fc","post","raw20"]].corr()
    out["hist_by_coin"]=r10.groupby("coin").apply(lambda d:sl(d,"hist"))
    out["hist_by_year"]=r10.groupby("yr").apply(lambda d:sl(d,"hist"))
    out["hist_by_window"]=r10.groupby("w").apply(lambda d:sl(d,"hist"))
    r10["hs"]=np.sign(r10["hist"])
    out["hist_sign"]=r10.groupby("hs").agg(n=("ex","size"),ex=("ex","mean"),fr=("fr","mean"),hist=("hist","mean"))
    d=r10.dropna(subset=["hist"]).copy()
    d["q"]=pd.qcut(d["hist"].rank(method="first"),4,labels=False)
    out["hist_quart"]=d.groupby("q").agg(n=("ex","size"),hist=("hist","mean"),fc=("fc","mean"),ex=("ex","mean"),fr=("fr","mean"))
    # spearman
    out["spearman_hist"]=pd.Series(stats.spearmanr(d["hist"],d["ex"]),index=["rho","p"])
    out["hist_desc"]=r10["hist"].describe()
    return out
