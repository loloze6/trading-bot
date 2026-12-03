def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].values
            allr.append(c[1:]/c[:-1]-1)
        drift[coin] = np.nanmean(np.concatenate(allr)) if allr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; h = b["high"].values; l = b["low"].values; o = b["open"].values
            n = len(b)
            rng = (h - l)
            cl = np.where(rng > 0, (h - c)/np.where(rng>0,rng,1), np.nan)
            ret1 = np.full(n, np.nan); ret1[1:] = c[1:]/c[:-1]-1
            rr = pd.Series(rng/c).rolling(20, min_periods=10).mean().shift(1).values
            ts = pd.to_datetime(b["timestamp"])
            for i in range(n):
                d = {"coin": coin, "win": w, "pos": i, "cl": cl[i],
                     "cc": (b["regime_trend"].iat[i]=="choppy") and (b["regime_agitation"].iat[i]=="calm"),
                     "trend": b["regime_trend"].iat[i], "agit": b["regime_agitation"].iat[i],
                     "day_ret": ret1[i], "relrange": (rng[i]/c[i])/rr[i] if rr[i]>0 else np.nan,
                     "year": ts.iat[i].year, "dkey": ts.iat[i].floor("D")}
                for hh in (1,2,3,5,10):
                    d[f"f{hh}"] = (c[i+hh]/c[i]-1 - hh*drift[coin]) if i+hh < n else np.nan
                    d[f"g{hh}"] = (i % hh == 0)
                rows.append(d)
    df = pd.DataFrame(rows)
    def dayt(s, col):
        g = s.groupby("dkey")[col].sum()
        m = s[col].mean()
        dev = (s[col]-m).groupby(s["dkey"]).sum()
        se = np.sqrt((dev**2).sum())/len(s)
        return m/se if se > 0 else np.nan
    cc = df[df["cc"] & df["cl"].notna()].copy()
    out["n_cc"] = len(cc)
    cc["q"] = pd.qcut(cc["cl"], 5, labels=False)
    out["cc quintile of close location (4=low close) dedrift fwd"] = cc.groupby("q").agg(n=("f1","count"), cl=("cl","mean"), f1=("f1","mean"), f2=("f2","mean"), f3=("f3","mean"), f5=("f5","mean"), f10=("f10","mean"))
    res = []
    for hh in (1,2,3,5,10):
        s = cc[cc[f"g{hh}"] & cc[f"f{hh}"].notna()]
        hi = s[s.q==4]; lo = s[s.q==0]
        res.append({"h": hh, "n": len(s), "lowclose_mean": hi[f"f{hh}"].mean(), "n_low": len(hi), "t_low_dayclustered": dayt(hi, f"f{hh}"),
                    "highclose_mean": lo[f"f{hh}"].mean(), "welch_low_minus_high": stats.ttest_ind(hi[f"f{hh}"], lo[f"f{hh}"], equal_var=False).statistic,
                    "spearman_cl_fwd": stats.spearmanr(s["cl"], s[f"f{hh}"]).correlation})
    out["horizons non-overlap"] = pd.DataFrame(res)
    cc["low"] = cc.q==4
    out["by coin f1 (True=low close quintile)"] = cc.groupby(["coin","low"])["f1"].agg(["count","mean"]).unstack()
    out["by year f1"] = cc.groupby(["year","low"])["f1"].agg(["count","mean"]).unstack()
    out["by window f1 low close"] = cc[cc.low].groupby("win")["f1"].agg(["count","mean"])
    lc = cc[cc.q==4].copy()
    lc["dq"] = pd.qcut(lc["day_ret"], 3, labels=False)
    lc["rq"] = pd.qcut(lc["relrange"], 3, labels=False)
    out["low close by day return tercile"] = lc.groupby("dq").agg(n=("f1","count"), dayret=("day_ret","mean"), f1=("f1","mean"), f3=("f3","mean"))
    out["low close by range tercile"] = lc.groupby("rq").agg(n=("f1","count"), rr=("relrange","mean"), f1=("f1","mean"), f3=("f3","mean"))
    a = df[df["cl"].notna()].copy()
    a["low"] = a["cl"] > 0.8
    out["regime x lowclose(>0.8) f1"] = a.groupby(["trend","agit","low"])["f1"].agg(["count","mean"]).unstack()
    cc["dq"] = pd.qcut(cc["day_ret"], 5, labels=False)
    out["cc by day return quintile"] = cc.groupby("dq").agg(n=("f1","count"), dr=("day_ret","mean"), f1=("f1","mean"), f3=("f3","mean"), f5=("f5","mean"))
    cc["rq"] = pd.qcut(cc["relrange"], 3, labels=False)
    out["cc range tercile x low"] = cc.groupby(["rq","low"])["f1"].agg(["count","mean"]).unstack()
    return out
