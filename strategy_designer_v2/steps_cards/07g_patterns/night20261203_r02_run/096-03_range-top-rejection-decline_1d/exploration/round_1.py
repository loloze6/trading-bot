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
            f = pd.DataFrame({
                "coin":coin,"win":w,
                "trend":b.regime_trend,"agit":b.regime_agitation,
                "r1":c/c.shift(1)-1,
                "r5":c/c.shift(5)-1,
                "r10":c/c.shift(10)-1,
                "r20":c/c.shift(20)-1,
                "clv":(c-l)/rng.replace(0,np.nan),
                "uw":(h-np.maximum(o,c))/mr,
                "lw":(np.minimum(o,c)-l)/mr,
                "rngr":rng/mr,
                "dhi":c/h.rolling(30).max()-1,
                "dlo":c/l.rolling(30).min()-1,
                "pos30":(c-l.rolling(30).min())/(h.rolling(30).max()-l.rolling(30).min()),
                "wd":pd.to_datetime(b.timestamp).dt.weekday,
                "f3":c.shift(-3)/c-1,
                "f5":c.shift(-5)/c-1,
                "grid3":(np.arange(len(b))%3==0),
                "grid5":(np.arange(len(b))%5==0),
                "alloc":b.postRebalance_current_allocation,
                "fc":b.forecast,
                "day":pd.to_datetime(b.timestamp).dt.floor("D"),
            })
            rows.append(f)
    d = pd.concat(rows, ignore_index=True)
    for hz in (3,5):
        g = d[d["grid%d"%hz]]
        drift = g.groupby("coin")["f%d"%hz].mean()
        d["u%d"%hz] = d["f%d"%hz] - d.coin.map(drift)
    out["drift3 per coin"] = d[d.grid3].groupby("coin")["f3"].agg(["mean","std","count"])
    cc = d[(d.trend=="choppy")&(d.agit=="calm")]
    out["choppy calm bars per coin/regime share"] = pd.DataFrame({"cc":cc.groupby("coin").size(),"all":d.groupby("coin").size()})
    out["regime cells: u3 mean on grid3"] = d[d.grid3].groupby(["trend","agit"])["u3"].agg(["mean","count"])
    def tab(sub, feat, hz, q=5):
        s = sub[sub["grid%d"%hz]].dropna(subset=[feat,"u%d"%hz]).copy()
        s["q"] = pd.qcut(s[feat], q, labels=False, duplicates="drop")
        r = s.groupby("q").agg(fmean=(feat,"mean"), u=("u%d"%hz,"mean"), sd=("u%d"%hz,"std"), n=("u%d"%hz,"count"))
        r["t"] = r.u/(r.sd/np.sqrt(r.n))
        rho = stats.spearmanr(s[feat], s["u%d"%hz])
        r.loc["spearman"] = [rho.correlation, rho.pvalue, np.nan, len(s), np.nan]
        return r.round(4)
    for feat in ["r1","r5","r10","r20","clv","uw","lw","rngr","dhi","dlo","pos30"]:
        out["cc u3 by "+feat] = tab(cc, feat, 3)
    for feat in ["r5","r10","pos30","rngr"]:
        out["cc u5 by "+feat] = tab(cc, feat, 5)
    s = cc[cc.grid3].dropna(subset=["u3"])
    wd = s.groupby("wd")["u3"].agg(["mean","std","count"]); wd["t"]=wd["mean"]/(wd["std"]/np.sqrt(wd["count"]))
    out["cc u3 by weekday"] = wd.round(4)
    yr = s.groupby(s.day.dt.year)["u3"].agg(["mean","count"])
    out["cc u3 by year"] = yr.round(4)
    # 1-day forward by weekday (all bars, choppy calm)
    cc2 = cc.copy(); cc2["f1"]=np.nan
    return out
