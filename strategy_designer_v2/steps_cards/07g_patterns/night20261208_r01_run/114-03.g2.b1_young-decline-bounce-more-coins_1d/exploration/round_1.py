def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 10
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            b["fwd"] = c.shift(-H) / c - 1
            b["fwd1"] = c.shift(-1) / c - 1
            b["past10"] = c / c.shift(10) - 1
            b["past1"] = c / c.shift(1) - 1
            b["past30"] = c / c.shift(30) - 1
            r = np.log(c).diff()
            b["vol20"] = r.rolling(20).std()
            # age in falling regime (consecutive falling bars within window)
            f = (b["regime_trend"] == "falling").astype(int)
            grp = (f != f.shift()).cumsum()
            b["fall_run"] = f.groupby(grp).cumsum()
            b["raw_age"] = b.get("debug_info.components.fall_age.last_history_value")
            b["dist200"] = np.nan
            b["coin"] = coin; b["win"] = w
            b["pos"] = np.arange(len(b))
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b[["coin","win","pos","fwd","fwd1","past10","past1","past30","vol20","fall_run","raw_age",
                           "regime_trend","regime_agitation","forecast","postRebalance_current_allocation","wd","yr"]])
    A = pd.concat(rows, ignore_index=True)
    g = A[(A["pos"] % H == 0) & A["fwd"].notna()].copy()
    drift = g.groupby("coin")["fwd"].mean()
    usual = g.groupby("coin")["fwd"].std()
    g["ex"] = g["fwd"] - g["coin"].map(drift)
    g["z"] = g["ex"] / g["coin"].map(usual)
    def summ(df, key):
        o = df.groupby(key, observed=True)["ex"].agg(["count","mean","std"])
        o["t"] = o["mean"] / (o["std"] / np.sqrt(o["count"]))
        return o.round(4)
    out = {}
    out["grid by trend x agitation"] = summ(g, ["regime_trend","regime_agitation"])
    fa = g[g["regime_trend"]=="falling"].copy()
    fa["age_b"] = pd.cut(fa["fall_run"], [0,20,40,80,160,10000])
    out["falling: by run age (days since falling label)"] = summ(fa, "age_b")
    fa["rawage_b"] = pd.qcut(-fa["raw_age"].astype(float), 5, duplicates="drop") if fa["raw_age"].notna().sum()>50 else None
    if fa["raw_age"].notna().sum()>50:
        out["falling: by bars below SMA (quintile)"] = summ(fa, "rawage_b")
    fa["p10q"] = pd.qcut(fa["past10"], 5)
    out["falling: by past10 quintile"] = summ(fa, "p10q")
    fa["p30q"] = pd.qcut(fa["past30"], 5)
    out["falling: by past30 quintile"] = summ(fa, "p30q")
    fa["volq"] = pd.qcut(fa["vol20"], 5)
    out["falling: by vol20 quintile"] = summ(fa, "volq")
    al = g.copy()
    al["p10q"] = pd.qcut(al["past10"], 5)
    out["all: by past10 quintile x trend"] = al.groupby(["regime_trend","p10q"], observed=True)["ex"].agg(["count","mean"]).round(4)
    # daily: weekday effect for all bars
    d = A[A["fwd1"].notna()]
    o = d.groupby("wd")["fwd1"].agg(["count","mean","std"]); o["t"]=o["mean"]/(o["std"]/np.sqrt(o["count"]))
    out["all bars next-day by weekday"] = o.round(5)
    # correlation of z with past10 by trend
    res = {}
    for k, s in g.groupby("regime_trend"):
        s = s.dropna(subset=["past10"])
        if len(s) > 30:
            sl = stats.linregress(s["past10"], s["ex"])
            res[k] = (len(s), round(sl.slope,4), round(sl.slope/sl.stderr,2))
    out["slope ex on past10 by trend (n,slope,t)"] = pd.DataFrame(res, index=["n","slope","t"]).T
    out["falling by year"] = summ(fa, "yr")
    return out
