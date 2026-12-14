def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        allr = []
        for w, df in wins.items():
            c = df["close"].astype(float)
            allr.append((c.shift(-1)/c-1).dropna())
        drift = pd.concat(allr).mean() if allr else 0.0
        for w, df in wins.items():
            d = df.copy()
            d["timestamp"] = pd.to_datetime(d["timestamp"])
            c = d["close"].astype(float); h = d["high"].astype(float); l = d["low"].astype(float); o = d["open"].astype(float)
            rng = (h-l)
            d["clv"] = np.where(rng>0, 2*(c-l)/rng-1, np.nan)
            d["nxt"] = c.shift(-1)/c-1
            d["ex_short"] = -(d["nxt"]-drift)
            d["r1"] = c/c.shift(1)-1
            d["r3"] = c/c.shift(3)-1
            d["r5"] = c/c.shift(5)-1
            d["r10"] = c/c.shift(10)-1
            d["r20"] = c/c.shift(20)-1
            d["width"] = (rng/c)/( (rng/c).rolling(20).mean())
            d["volr"] = d["volume"].astype(float)/d["volume"].astype(float).rolling(20).mean()
            d["dist_hi20"] = c/h.rolling(20).max()-1
            d["dist_lo20"] = c/l.rolling(20).min()-1
            d["upwick"] = np.where(rng>0,(h-np.maximum(o,c))/rng,np.nan)
            d["body"] = np.where(rng>0,(c-o)/rng,np.nan)
            vol20 = d["r1"].rolling(20).std()
            d["r1z"] = d["r1"]/vol20
            d["r5z"] = d["r5"]/(vol20*np.sqrt(5))
            d["wd"] = d["timestamp"].dt.weekday
            d["year"] = d["timestamp"].dt.year
            d["day"] = d["timestamp"].dt.floor("D")
            d["coin"] = coin; d["win"] = w
            d["ca"] = (d["regime_trend"]=="choppy")&(d["regime_agitation"]=="agitated")
            d["alloc"] = d["postRebalance_current_allocation"].astype(float)
            d["gain"] = d["alloc"]*d["nxt"]
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    A = A[A["nxt"].notna()]
    CA = A[A["ca"]].copy()
    def tday(sub):
        s = sub.groupby("day")["ex_short"].agg(["sum","count"])
        n = s["count"].sum(); m = sub["ex_short"].mean()
        dev = sub.assign(dv=sub["ex_short"]-m).groupby("day")["dv"].sum()
        D=len(dev)
        se = np.sqrt((dev**2).sum()*D/(D-1))/n if D>1 else np.nan
        return m, m/se if se else np.nan, n, D
    out = {}
    out["n_ca_bars"] = len(CA)
    feats = ["clv","r1z","r5z","r10","r20","width","volr","dist_hi20","dist_lo20","upwick","body"]
    tab=[]
    for f in feats:
        sub = CA[CA[f].notna()]
        q = pd.qcut(sub[f].rank(method="first"),5,labels=False)
        for k in range(5):
            m,t,n,D = tday(sub[q==k])
            tab.append({"feat":f,"q":k,"fmean":sub[f][q==k].mean(),"ex_short_bps":m*1e4,"t":t,"n":n})
    out["quintiles_ca"] = pd.DataFrame(tab).round(3)
    # same on all other regimes for clv
    O = A[~A["ca"] & A["regime_trend"].ne("unknown")]
    tab2=[]
    for (tr,ag),sub in O.groupby(["regime_trend","regime_agitation"]):
        sub=sub[sub["clv"].notna()]
        q=pd.qcut(sub["clv"].rank(method="first"),3,labels=False)
        for k in range(3):
            m,t,n,D=tday(sub[q==k]); tab2.append({"reg":tr+"_"+ag,"clv_tercile":k,"ex_short_bps":m*1e4,"t":t,"n":n})
    out["clv_by_regime"]=pd.DataFrame(tab2).round(3)
    # weekday, year in CA
    out["ca_weekday"]=pd.DataFrame([dict(wd=k,**dict(zip(["bps","t","n","D"],tday(g)))) for k,g in CA.groupby("wd")]).assign(bps=lambda x:x.bps*1e4).round(3)
    out["ca_year"]=pd.DataFrame([dict(y=k,**dict(zip(["bps","t","n","D"],tday(g)))) for k,g in CA.groupby("year")]).assign(bps=lambda x:x.bps*1e4).round(3)
    out["ca_coin"]=pd.DataFrame([dict(c=k,**dict(zip(["bps","t","n","D"],tday(g)))) for k,g in CA.groupby("coin")]).assign(bps=lambda x:x.bps*1e4).round(3)
    # book gain in CA by clv tercile & position
    pos = CA[CA["alloc"]<0]
    out["book_pos_bars"]=len(pos)
    out["book_gain_by_clvq"]=pos.groupby(pd.qcut(pos["clv"],3,labels=False))[["gain","clv","alloc"]].mean().round(5)
    # correlations (Spearman) of features with ex_short in CA
    cor=[]
    for f in feats:
        s=CA[[f,"ex_short"]].dropna(); r,p=stats.spearmanr(s[f],s["ex_short"]); cor.append({"f":f,"rho":r,"p":p,"n":len(s)})
    out["spearman_ca"]=pd.DataFrame(cor).round(4)
    return out
