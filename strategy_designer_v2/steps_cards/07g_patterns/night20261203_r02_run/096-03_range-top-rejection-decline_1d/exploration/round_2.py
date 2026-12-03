def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            if len(b) < 40: continue
            o,h,l,c = b.open,b.high,b.low,b.close
            rng = (h-l)
            mr = rng.shift(1).rolling(30).mean()
            r1 = c/c.shift(1)-1
            up = (r1>0).astype(int)
            run = up.groupby((up==0).cumsum()).cumsum()
            hh30 = h.shift(1).rolling(30).max()
            f = pd.DataFrame({
                "coin":coin,"win":w,
                "trend":b.regime_trend,"agit":b.regime_agitation,
                "r1":r1,
                "r1n":(c-c.shift(1))/mr,
                "r3n":(c-c.shift(3))/mr,
                "body":(c-o)/mr,
                "clv":(c-l)/rng.replace(0,np.nan),
                "uw":(h-np.maximum(o,c))/mr,
                "run":run,
                "push":(h>=hh30)&(c<hh30),
                "brk":(c>=hh30),
                "f1":c.shift(-1)/c-1,
                "f3":c.shift(-3)/c-1,
                "grid3":(np.arange(len(b))%3==0),
                "day":pd.to_datetime(b.timestamp).dt.floor("D"),
                "wd":pd.to_datetime(b.timestamp).dt.weekday,
            })
            rows.append(f)
    d = pd.concat(rows, ignore_index=True)
    g = d[d.grid3]
    drift = g.groupby("coin")["f3"].mean()
    d["u3"] = d["f3"] - d.coin.map(drift)
    cc = d[(d.trend=="choppy")&(d.agit=="calm")]
    s = cc[cc.grid3].dropna(subset=["u3"]).copy()
    def ct(x):
        dd = x.groupby("day")["u3"].sum(); n=len(dd)
        m = x["u3"].mean()
        se = np.sqrt((dd - dd.mean()*0 - x.groupby("day")["u3"].size()*m).pow(2).sum())/len(x) if n>1 else np.nan
        return pd.Series({"mean":m,"n":len(x),"days":n,"t":m/se if se else np.nan})
    out["cc all grid3"] = ct(s)
    # up day magnitude normalised, positive only
    for feat in ["r1n","r3n","body"]:
        x = s.dropna(subset=[feat]).copy()
        x["q"] = pd.qcut(x[feat],4,labels=False,duplicates="drop")
        r = x.groupby("q").apply(ct); r["fmean"]=x.groupby("q")[feat].mean()
        pos = x[x[feat]>0]
        rho = stats.spearmanr(pos[feat],-pos["u3"])
        r.loc["spearman pos (feat vs fall)"]=[rho.correlation,len(pos),np.nan,rho.pvalue,np.nan]
        out["cc u3 by "+feat]=r.round(4)
    # up days: by close location
    upd = s[s.r1>0].copy()
    upd["clvh"] = np.where(upd.clv>=0.5,"close upper half","close lower half")
    out["cc up days by clv half"] = upd.groupby("clvh").apply(ct).round(4)
    out["cc push vs brk vs other"] = s.assign(k=np.where(s.push,"push",np.where(s.brk,"brk","other"))).groupby("k").apply(ct).round(4)
    out["cc run length"] = s.assign(k=s.run.clip(upper=3)).groupby("k").apply(ct).round(4)
    # top r1n half per coin and per window/year
    top = s[s.r1n>s.r1n.median()]
    out["top r1n by coin"] = top.groupby("coin").apply(ct).round(4)
    out["top r1n by year"] = top.groupby(top.day.dt.year).apply(ct).round(4)
    out["cc bottom r1n by coin"] = s[s.r1n<=s.r1n.median()].groupby("coin").apply(ct).round(4)
    # weekday on all bars (non grid) 1-day
    a = cc.dropna(subset=["f1"])
    wd = a.groupby("wd")["f1"].agg(["mean","std","count"]); wd["t"]=wd["mean"]/(wd["std"]/np.sqrt(wd["count"]))
    out["cc f1 by weekday all bars"]=wd.round(4)
    # other regimes: r1n top quartile u3 (check whether specific to cc)
    gg = d[d.grid3].dropna(subset=["u3","r1n"]).copy()
    gg["top"]=gg.r1n>gg.groupby(["trend","agit"]).r1n.transform("median")
    out["r1n top-minus-bottom u3 by regime"]=gg.groupby(["trend","agit","top"])["u3"].mean().unstack().round(4)
    return out
