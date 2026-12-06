def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; h = b["high"]; l = b["low"]
            hh = h.rolling(20, min_periods=20).max(); ll = l.rolling(20, min_periods=20).min()
            pos = (c - ll) / (hh - ll)
            ret20 = c / c.shift(20) - 1
            rng = (h - l) / c
            usual = rng.rolling(60, min_periods=20).median()
            wide = rng / usual
            dayret = c / c.shift(1) - 1
            ret5 = c / c.shift(5) - 1
            for H in [1, 3, 5, 10]:
                fwd = c.shift(-H) / c - 1
                idx = np.arange(0, len(b), H)
                for i in idx:
                    if pd.isna(fwd.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, H=H, fwd=fwd.iloc[i], pos=pos.iloc[i], ret20=ret20.iloc[i],
                                     wide=wide.iloc[i], dayret=dayret.iloc[i], ret5=ret5.iloc[i],
                                     cc=(b["regime_trend"].iloc[i] == "choppy") and (b["regime_agitation"].iloc[i] == "calm"),
                                     year=pd.Timestamp(b["timestamp"].iloc[i]).year))
    df = pd.DataFrame(rows)
    df["ex"] = df["fwd"] - df.groupby(["coin", "H"])["fwd"].transform("mean")
    cc = df[df.cc]
    def slope(d, x):
        d = d.dropna(subset=[x, "ex"])
        if len(d) < 10: return (np.nan, np.nan, len(d))
        r = stats.linregress(d[x], d["ex"])
        return (r.slope, r.slope / r.stderr, len(d))
    res = []
    for H in [1, 3, 5, 10]:
        d = cc[cc.H == H]
        for x in ["pos", "wide", "ret20", "dayret", "ret5"]:
            s, t, n = slope(d, x); res.append(dict(H=H, x=x, sub="all cc", slope=s, t=t, n=n))
        dp = d[d.ret20 > 0]
        for x in ["pos", "wide"]:
            s, t, n = slope(dp, x); res.append(dict(H=H, x=x, sub="cc ret20>0", slope=s, t=t, n=n))
        dn = d[d.ret20 <= 0]
        for x in ["pos", "wide"]:
            s, t, n = slope(dn, x); res.append(dict(H=H, x=x, sub="cc ret20<=0", slope=s, t=t, n=n))
    out["slopes"] = pd.DataFrame(res)
    d3 = cc[cc.H == 3].dropna(subset=["pos", "ret20"]).copy()
    d3["posq"] = pd.qcut(d3["pos"], 4, labels=False, duplicates="drop")
    d3["r20s"] = np.where(d3.ret20 > 0, "up20", "down20")
    out["H3 by pos quartile x ret20 sign"] = d3.groupby(["r20s", "posq"])["ex"].agg(["mean", "count", lambda s: s.mean() / (s.std() / np.sqrt(len(s)))])
    d3w = cc[cc.H == 3].dropna(subset=["wide"]).copy()
    d3w["wq"] = pd.qcut(d3w["wide"], 4, labels=False, duplicates="drop")
    out["H3 by wide quartile"] = d3w.groupby("wq")["ex"].agg(["mean", "count", lambda s: s.mean() / (s.std() / np.sqrt(len(s)))])
    out["H3 cc by coin"] = cc[cc.H == 3].groupby("coin")["ex"].agg(["mean", "count"])
    out["H3 cc by year"] = cc[cc.H == 3].groupby("year")["ex"].agg(["mean", "count"])
    out["cc share of bars H1"] = float(df[df.H == 1].cc.mean())
    out["mean fwd raw H3 cc vs all"] = pd.Series({"cc": cc[cc.H == 3].fwd.mean(), "all": df[df.H == 3].fwd.mean(), "cc_ex": cc[cc.H == 3].ex.mean()})
    return out
