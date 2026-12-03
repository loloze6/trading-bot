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
            loc = np.where(rng > 0, (h - c)/np.where(rng>0,rng,1), np.nan)
            ret1 = np.full(n, np.nan); ret1[1:] = c[1:]/c[:-1]-1
            # 20-day mean range relative
            rr = pd.Series(rng/c).rolling(20, min_periods=10).mean().shift(1).values
            for i in range(n):
                d = {"coin": coin, "win": w, "pos": i, "loc": loc[i], "cc": (b["regime_trend"].iat[i]=="choppy") and (b["regime_agitation"].iat[i]=="calm"),
                     "trend": b["regime_trend"].iat[i], "agit": b["regime_agitation"].iat[i],
                     "day_ret": ret1[i], "body": (c[i]-o[i])/o[i], "relrange": (rng[i]/c[i])/rr[i] if rr[i]>0 else np.nan,
                     "year": pd.Timestamp(b["timestamp"].iat[i]).year}
                for hh in (1,2,3,5,10):
                    d[f"f{hh}"] = (c[i+hh]/c[i]-1 - hh*drift[coin]) if i+hh < n else np.nan
                    d[f"g{hh}"] = (i % hh == 0)
                rows.append(d)
    df = pd.DataFrame(rows)
    cc = df[df.cc & df.loc.notna()].copy()
    out["n_cc"] = len(cc)
    cc["q"] = pd.qcut(cc["loc"], 5, labels=False)
    tab = cc.groupby("q").agg(n=("f1","count"), loc=("loc","mean"), f1=("f1","mean"), f2=("f2","mean"), f3=("f3","mean"), f5=("f5","mean"), f10=("f10","mean"))
    out["cc quintile of loc (4=low close) mean dedrift fwd"] = tab
    # non-overlapping grids, top vs bottom quintile per horizon
    res = []
    for hh in (1,2,3,5,10):
        s = cc[cc[f"g{hh}"] & cc[f"f{hh}"].notna()]
        hi = s[s.q==4][f"f{hh}"]; lo = s[s.q==0][f"f{hh}"]
        r = stats.spearmanr(s["loc"], s[f"f{hh}"])
        res.append({"h": hh, "n": len(s), "lowclose_mean": hi.mean(), "n_low": len(hi), "t_low": hi.mean()/(hi.std()/np.sqrt(len(hi))), "highclose_mean": lo.mean(), "welch_low_minus_high": stats.ttest_ind(hi, lo, equal_var=False).statistic, "spearman": r.correlation})
    out["horizons non-overlap"] = pd.DataFrame(res)
    # by coin
    cc["low"] = cc.q==4
    out["by coin f1"] = cc.groupby(["coin","low"])["f1"].agg(["count","mean"]).unstack()
    out["by year f1"] = cc.groupby(["year","low"])["f1"].agg(["count","mean"]).unstack()
    # low close conditioned on day return sign and range
    lc = cc[cc.q==4]
    lc = lc.assign(dq=pd.qcut(lc["day_ret"], 3, labels=False), rq=pd.qcut(lc["relrange"], 3, labels=False))
    out["low close by day return tercile"] = lc.groupby("dq").agg(n=("f1","count"), dayret=("day_ret","mean"), f1=("f1","mean"), f3=("f3","mean"))
    out["low close by range tercile"] = lc.groupby("rq").agg(n=("f1","count"), rr=("relrange","mean"), f1=("f1","mean"), f3=("f3","mean"))
    # other regimes for comparison
    a = df[df.loc.notna()].copy()
    a["low"] = a["loc"] > 0.8
    out["regime x lowclose f1"] = a.groupby(["trend","agit","low"])["f1"].agg(["count","mean"]).unstack()
    # whole cc: day return terciles (sharp fall?) f1
    cc["dq"] = pd.qcut(cc["day_ret"], 5, labels=False)
    out["cc by day return quintile"] = cc.groupby("dq").agg(n=("f1","count"), dr=("day_ret","mean"), f1=("f1","mean"), f3=("f3","mean"), f5=("f5","mean"))
    return out
