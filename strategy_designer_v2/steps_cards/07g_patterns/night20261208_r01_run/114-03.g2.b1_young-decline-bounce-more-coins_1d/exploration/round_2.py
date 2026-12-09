def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 10
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            ts = pd.to_datetime(b["timestamp"])
            b["fwd"] = c.shift(-H) / c - 1
            b["fwd1"] = c.shift(-1) / c - 1
            b["fwd5"] = c.shift(-5) / c - 1
            b["past10"] = c / c.shift(10) - 1
            b["past30"] = c / c.shift(30) - 1
            b["past60"] = c / c.shift(60) - 1
            sma = c.rolling(200, min_periods=200).mean()
            b["dist200"] = c / sma - 1
            t = b["regime_trend"]
            # previous non-choppy trend state within window
            prev = t.where(t.isin(["rising", "falling"])).ffill().shift(1)
            b["prev_trend"] = prev.fillna("none")
            ch = (t == "choppy").astype(int)
            grp = (ch != ch.shift()).cumsum()
            b["chop_run"] = ch.groupby(grp).cumsum()
            b["coin"] = coin; b["win"] = w
            b["pos"] = np.arange(len(b))
            b["day"] = ts.dt.floor("D").astype("int64")
            b["wd"] = ts.dt.weekday
            b["yr"] = ts.dt.year
            rows.append(b[["coin","win","pos","fwd","fwd1","fwd5","past10","past30","past60","dist200",
                           "prev_trend","chop_run","regime_trend","regime_agitation","day","wd","yr"]])
    A = pd.concat(rows, ignore_index=True)
    g = A[(A["pos"] % H == 0) & A["fwd"].notna()].copy()
    drift = g.groupby("coin")["fwd"].mean()
    g["ex"] = g["fwd"] - g["coin"].map(drift)
    def dayt(df, col="ex"):
        s = df.groupby("day")[col].sum()
        n = df[col].count()
        if len(s) < 3: return (n, len(s), np.nan, np.nan)
        m = df[col].mean()
        dev = (df[col] - m).groupby(df["day"]).sum()
        se = np.sqrt((dev**2).sum()) / n
        return (n, len(s), round(m,4), round(m/se,2))
    def tab(df, key, col="ex"):
        r = {}
        for k, s in df.groupby(key, observed=True):
            r[str(k)] = dayt(s, col)
        return pd.DataFrame(r, index=["n","days","mean","t_day"]).T
    out = {}
    ch = g[g["regime_trend"]=="choppy"].copy()
    out["choppy all (n,days,mean,t)"] = pd.DataFrame([dayt(ch)], columns=["n","days","mean","t_day"])
    out["choppy by previous trend"] = tab(ch, "prev_trend")
    out["choppy by window"] = tab(ch, "win")
    out["choppy by year"] = tab(ch, "yr")
    out["choppy by coin"] = tab(ch, "coin")
    ch["d200q"] = pd.qcut(ch["dist200"], 3, duplicates="drop")
    out["choppy by dist200 tercile"] = tab(ch, "d200q")
    ch["p30q"] = pd.qcut(ch["past30"], 3)
    out["choppy by past30 tercile"] = tab(ch, "p30q")
    ch["p60q"] = pd.qcut(ch["past60"], 3)
    out["choppy by past60 tercile"] = tab(ch, "p60q")
    ch["ageb"] = pd.cut(ch["chop_run"], [0,10,20,40,10000])
    out["choppy by days in choppy"] = tab(ch, "ageb")
    res = {}
    for k in ["past10","past30","past60","dist200"]:
        s = ch.dropna(subset=[k])
        sl = stats.linregress(s[k], s["ex"])
        res[k] = (len(s), round(sl.slope,4), round(sl.slope/sl.stderr,2))
    out["choppy slope of ex on (n,slope,t)"] = pd.DataFrame(res, index=["n","slope","t"]).T
    # 5-day horizon grid for choppy
    g5 = A[(A["pos"] % 5 == 0) & A["fwd5"].notna()].copy()
    g5["ex5"] = g5["fwd5"] - g5["coin"].map(g5.groupby("coin")["fwd5"].mean())
    out["choppy 5-day grid by agitation"] = tab(g5[g5["regime_trend"]=="choppy"], "regime_agitation", "ex5")
    # falling: extremes of past10
    fa = g[g["regime_trend"]=="falling"].copy()
    fa["p10q"] = pd.qcut(fa["past10"], 5, labels=False)
    out["falling by past10 quintile, day t"] = tab(fa, "p10q")
    # weekday next day, day-clustered, by year
    d = A[A["fwd1"].notna()].copy()
    d["ex1"] = d["fwd1"] - d["coin"].map(d.groupby("coin")["fwd1"].mean())
    out["weekday next-day excess, day t"] = tab(d, "wd", "ex1")
    fr = d[d["wd"]==4]
    out["friday excess by year"] = tab(fr, "yr", "ex1")
    return out
