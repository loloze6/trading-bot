def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 10
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            v10 = r.rolling(10).std()
            v90 = r.rolling(90, min_periods=60).std()
            ratio = v10 / v90 - 1
            ret10p = c / c.shift(10) - 1
            ret30p = c / c.shift(30) - 1
            fwd = c.shift(-H) / c - 1
            reg = b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str)
            ts = pd.to_datetime(b["timestamp"])
            for i in range(0, len(b), H):
                if i + H >= len(b):
                    break
                rows.append(dict(coin=coin, win=w, ratio=ratio.iloc[i], past10=ret10p.iloc[i],
                                 past10z=ret10p.iloc[i] / (v90.iloc[i] * np.sqrt(10)) if v90.iloc[i] > 0 else np.nan,
                                 past30z=ret30p.iloc[i] / (v90.iloc[i] * np.sqrt(30)) if v90.iloc[i] > 0 else np.nan,
                                 fwd=fwd.iloc[i], reg=reg.iloc[i], fc=b["forecast"].iloc[i],
                                 trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i],
                                 day=ts.iloc[i].normalize(), yr=ts.iloc[i].year, wd=ts.iloc[i].weekday()))
    d = pd.DataFrame(rows)
    drift = d.groupby("coin")["fwd"].mean()
    usual = d.groupby("coin")["fwd"].std()
    d["ex"] = d["fwd"] - d["coin"].map(drift)
    d["exz"] = d["ex"] / d["coin"].map(usual)
    out = {}
    def slope(s, x, y="ex"):
        s = s.dropna(subset=[x, y])
        if len(s) < 15: return dict(n=len(s), slope=np.nan, t=np.nan, days=np.nan)
        lr = stats.linregress(s[x], s[y])
        return dict(n=len(s), slope=lr.slope, t=lr.slope / lr.stderr, days=s["day"].nunique())
    res = {}
    for reg, s in d.groupby("reg"):
        for x in ["past10z", "past30z", "ratio", "fc"]:
            res[(reg, x)] = slope(s, x)
    for tr, s in d.groupby("trend"):
        for x in ["past10z", "past30z"]:
            res[("trend " + tr, x)] = slope(s, x)
    for x in ["past10z", "past30z", "ratio"]:
        res[("all", x)] = slope(d, x)
    out["slopes"] = pd.DataFrame(res).T
    # falling calm and choppy agitated by past30z tercile
    for reg in ["falling calm", "choppy agitated", "choppy calm"]:
        s = d[d["reg"] == reg].dropna(subset=["past30z", "ex"]).copy()
        s["q"] = pd.qcut(s["past30z"], 3, labels=False, duplicates="drop")
        out[reg + " ex by past30z tercile"] = s.groupby("q").agg(n=("ex", "size"), p30=("past30z", "mean"),
                                                                 ex=("ex", "mean"), exz=("exz", "mean"))
    # stability: falling calm and choppy agitated ex by year
    for reg in ["falling calm", "choppy agitated"]:
        s = d[d["reg"] == reg]
        out[reg + " ex by year"] = s.groupby("yr")["ex"].agg(["count", "mean"])
    # past30z slope all by year
    yy = {}
    for y, s in d.groupby("yr"):
        yy[y] = slope(s, "past30z")
    out["all past30z slope by year"] = pd.DataFrame(yy).T
    # book: worst/best days, regime and forecast
    dd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            dd.append(x.assign(coin=coin)[["book_return", "coin_return"]])
    dd = pd.concat(dd).dropna()
    dd = dd[dd["book_return"] != 0]
    out["book days nonzero: n, mean, corr with coin"] = f"n={len(dd)} mean={dd.book_return.mean():.5f} corr={dd.book_return.corr(dd.coin_return):.3f}"
    return out
