import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    rows=[]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]; h=b["high"]; l=b["low"]; o=b["open"]
            f=pd.DataFrame({"coin":coin,"win":w})
            f["pos"]=np.arange(len(b))
            f["ret1"]=c.pct_change()
            f["ret3p"]=c/c.shift(3)-1
            f["ret10"]=c/c.shift(10)-1
            hh=h.rolling(20).max(); ll=l.rolling(20).min()
            f["rpos20"]=(c-ll)/(hh-ll)
            f["clv"]=(c-l)/(h-l)
            r=np.log(c).diff()
            f["vol20"]=r.rolling(20).std()
            f["rng_rel"]=((h-l)/c)/((h-l)/c).rolling(20).mean()
            f["vol_rel"]=b["volume"]/b["volume"].rolling(20).mean()
            f["z1"]=f["ret1"]/f["vol20"]
            f["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            f["dn_streak"]=(r<0).astype(int).groupby((r>=0).cumsum()).cumsum()
            for H in (1,3,5):
                f[f"fwd{H}"]=c.shift(-H)/c-1
            f["ca"]=(b["regime_trend"]=="choppy")&(b["regime_agitation"]=="agitated")
            f["alloc"]=b["postRebalance_current_allocation"]
            rows.append(f)
    d=pd.concat(rows,ignore_index=True)
    d["day"]=d.groupby(["coin","win"]).cumcount()  # placeholder
    out={}
    for H in (1,3,5):
        g=d[d.pos%H==0]
        drift=g.groupby("coin")[f"fwd{H}"].mean()
        d[f"ex{H}"]=d[f"fwd{H}"]-d.coin.map(drift)
    ca=d[d.ca]
    out["n_ca_bars"]=int(len(ca))
    res=[]
    for H in (1,3,5):
        g=ca[ca.pos%H==0]
        for feat in ["ret1","ret3p","ret10","rpos20","clv","vol20","rng_rel","vol_rel","z1","dn_streak"]:
            x=g[[feat,f"ex{H}"]].dropna()
            if len(x)<30: continue
            sl=stats.linregress(x[feat],x[f"ex{H}"])
            q=pd.qcut(x[feat].rank(method="first"),5,labels=False)
            m=x.groupby(q)[f"ex{H}"].mean()
            res.append({"H":H,"feat":feat,"n":len(x),"slope_t":round(sl.slope/sl.stderr,2),
                        "q1":round(m.iloc[0]*100,2),"q3":round(m.iloc[2]*100,2),"q5":round(m.iloc[4]*100,2)})
    out["feature_slopes"]=pd.DataFrame(res)
    g=ca[ca.pos%3==0]
    out["wd_ex3"]=g.groupby("wd")["ex3"].agg(["mean","count"])
    # down vs up day x rpos
    g2=g.dropna(subset=["rpos20","ret1"]).copy()
    g2["dn"]=g2.ret1<0
    g2["rq"]=pd.cut(g2.rpos20,[-.01,.25,.5,.75,1.01])
    out["dn_x_rpos_ex3"]=g2.groupby(["dn","rq"])["ex3"].agg(["mean","count"])
    out["by_year_ca_ex3"]=g.groupby("win")["ex3"].agg(["mean","count"])
    out["by_coin_ca_ex3"]=g.groupby("coin")["ex3"].agg(["mean","count"])
    return out
