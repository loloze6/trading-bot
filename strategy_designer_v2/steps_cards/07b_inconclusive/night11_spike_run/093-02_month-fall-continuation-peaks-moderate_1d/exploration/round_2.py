def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out={}
    for H in (3,5,7,10):
        rows=[]
        for coin,ws in data["bars"].items():
            for w,b in ws.items():
                b=b.reset_index(drop=True)
                c=b["close"].astype(float)
                r=c.pct_change()
                depth=(c/c.shift(30)-1)/(r.rolling(20).std()*np.sqrt(30))
                fwd=c.shift(-H)/c-1
                v30=r.rolling(30).std()
                vmed=v30.rolling(365,min_periods=120).median()
                tr60=c/c.shift(60)-1
                ts=pd.to_datetime(b["timestamp"])
                for i in range(0,len(b),H):
                    rows.append(dict(coin=coin,w=w,depth=depth[i],fwd=fwd[i],
                        agit=(v30[i]>vmed[i]) if pd.notna(vmed[i]) else np.nan,
                        tr=tr60[i],day=ts.iloc[i].floor("D"),year=ts.iloc[i].year))
        d=pd.DataFrame(rows).dropna(subset=["fwd"])
        d["sh"]=-(d.fwd-d.coin.map(d.groupby("coin")["fwd"].mean()))
        neg=d[d.depth<0].dropna(subset=["depth"]).copy()
        neg["grp"]=pd.cut(neg.depth,[-10,-1.5,-0.3,0],labels=["extreme","moderate","shallow"])
        def ct(g):
            s=g.groupby("day")["sh"].sum()-g["sh"].mean()*g.groupby("day").size()
            se=np.sqrt((s**2).sum())/len(g)
            return pd.Series(dict(n=len(g),days=g.day.nunique(),mean=g.sh.mean(),t_day=g.sh.mean()/se))
        tab=neg.groupby("grp").apply(ct)
        m=neg[neg.grp=="moderate"].sh; e=neg[neg.grp!="moderate"].sh
        tab.loc["mod_minus_rest_welch_t"]=[len(m),np.nan,m.mean()-e.mean(),stats.ttest_ind(m,e,equal_var=False)[0]]
        out[f"H{H} groups"]=tab
        if H==7:
            mod=neg[neg.grp=="moderate"].copy()
            out["H7 moderate by agitation"]=mod.groupby("agit").apply(ct)
            mod["trend"]=pd.cut(mod.tr,[-10,-0.1,0.1,100],labels=["falling","choppy","rising"])
            out["H7 moderate by trend"]=mod.groupby("trend").apply(ct)
            out["H7 moderate by year"]=mod.groupby("year").apply(ct)
            out["H7 moderate by coin"]=mod.groupby("coin").apply(ct)
            neg["b"]=pd.cut(neg.depth,[-10,-1.5,-1.0,-0.6,-0.3,0])
            out["H7 fine bins"]=neg.groupby("b").apply(ct)
    return out
