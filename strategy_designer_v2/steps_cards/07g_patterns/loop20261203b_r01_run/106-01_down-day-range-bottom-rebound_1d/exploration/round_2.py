import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    rows=[]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b=b.reset_index(drop=True).copy()
            if len(b)<30: continue
            c=b["close"].astype(float); h=b["high"].astype(float); l=b["low"].astype(float); o=b["open"].astype(float)
            f=pd.DataFrame(index=b.index)
            f["coin"]=coin; f["win"]=w
            f["pos"]=np.arange(len(b))
            f["ret1"]=c.pct_change()
            f["ret3p"]=c/c.shift(3)-1
            f["ret10"]=c/c.shift(10)-1
            hh=h.rolling(20).max(); ll=l.rolling(20).min()
            f["rpos20"]=(c-ll)/(hh-ll)
            f["clv"]=(c-l)/(h-l).replace(0,np.nan)
            r=np.log(c).diff()
            f["vol20"]=r.rolling(20).std()
            hl=(h-l)/c
            f["rng_rel"]=hl/hl.rolling(20).mean()
            f["vol_rel"]=b["volume"].astype(float)/b["volume"].astype(float).rolling(20).mean()
            f["z1"]=f["ret1"]/f["vol20"]
            f["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            neg=(r<0).astype(int)
            f["dn_streak"]=neg.groupby((neg==0).cumsum()).cumsum()
            for H in (1,3,5):
                f[f"fwd{H}"]=c.shift(-H)/c-1
            f["ca"]=((b["regime_trend"]=="choppy")&(b["regime_agitation"]=="agitated")).values
            f["alloc"]=b["postRebalance_current_allocation"].astype(float)
            rows.append(f)
    d=pd.concat(rows,ignore_index=True)
    out={}
    for H in (1,3,5):
        g=d[d.pos%H==0]
        drift=g.groupby("coin")[f"fwd{H}"].mean()
        d[f"ex{H}"]=d[f"fwd{H}"]-d["coin"].map(drift)
    ca=d[d.ca]
    out["n_ca_bars"]=int(len(ca))
    res=[]
    for H in (1,3,5):
        g=ca[ca.pos%H==0]
        for feat in ["ret1","ret3p","ret10","rpos20","clv","vol20","rng_rel","vol_rel","z1","dn_streak"]:
            x=g[[feat,f"ex{H}"]].replace([np.inf,-np.inf],np.nan).dropna()
            if len(x)<30: continue
            sl=stats.linregress(x[feat],x[f"ex{H}"])
            q=pd.qcut(x[feat].rank(method="first"),5,labels=False)
            a=x[f"ex{H}"][q==0]; z=x[f"ex{H}"][q==4]
            tt=stats.ttest_ind(z,a,equal_var=False).statistic
            res.append({"H":H,"feat":feat,"n":len(x),"slope_t":round(sl.slope/sl.stderr,2),
                        "q1%":round(a.mean()*100,2),"q5%":round(z.mean()*100,2),"q5-q1 t":round(tt,2)})
    out["feature_slopes"]=pd.DataFrame(res)
    g=ca[ca.pos%3==0]
    out["wd_ex3"]=g.groupby("wd")["ex3"].agg(["mean","count"])
    g2=g.dropna(subset=["rpos20","ret1","ex3"]).copy()
    g2["dn"]=g2.ret1<0
    g2["rq"]=pd.cut(g2.rpos20,[-.01,.25,.5,.75,1.01])
    out["dn_x_rpos_ex3"]=g2.groupby(["dn","rq"])["ex3"].agg(["mean","count"])
    g2["zq"]=pd.cut(g2.z1,[-99,-2,-1,0,1,2,99])
    out["z1_bins_ex3"]=g2.groupby("zq")["ex3"].agg(["mean","std","count"])
    g2["rr"]=pd.qcut(g2.rng_rel.rank(method="first"),3,labels=["narrow","mid","wide"])
    out["dn_x_range_ex3"]=g2.groupby(["dn","rr"])["ex3"].agg(["mean","count"])
    out["by_win_ca_ex3"]=g.groupby("win")["ex3"].agg(["mean","count"])
    out["by_coin_ca_ex3"]=g.groupby("coin")["ex3"].agg(["mean","count"])
    # all regimes baseline
    d["reg"]=np.where(d.ca,"ca","other")
    out["drift3_ca_vs_other"]=d[d.pos%3==0].groupby("reg")["ex3"].agg(["mean","count"])
    # book days
    bd=[]
    for coin,wins in data["days"].items():
        for w,dd in wins.items():
            x=dd[["book_return","coin_return"]].copy(); x["coin"]=coin; bd.append(x)
    bd=pd.concat(bd,ignore_index=True).dropna()
    act=bd[bd.book_return.abs()>1e-9]
    out["book_active_days"]=int(len(act))
    out["book_vs_coin_corr"]=float(act.book_return.corr(act.coin_return))
    q=act.book_return.quantile([.05,.95])
    out["book_tail_share_gain"]=float(act.book_return[act.book_return>q[.95]].sum()/act.book_return.sum()) if act.book_return.sum()!=0 else np.nan
    return out
