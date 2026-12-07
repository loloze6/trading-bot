def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    rows = []      # per coin-bar rows
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            b["ret1"] = c.shift(-1) / c - 1
            b["pos"] = b["postRebalance_current_allocation"].astype(float).fillna(0)
            b["gain"] = b["pos"] * b["ret1"]
            reg = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            b["inreg"] = reg
            # age of the current regime run (from window start)
            grp = (reg != reg.shift()).cumsum()
            b["age"] = reg.groupby(grp).cumsum().where(reg, 0)
            for h in (1, 5, 10, 20):
                b[f"fwd{h}"] = c.shift(-h) / c - 1
            b["past10"] = c / c.shift(10) - 1
            b["past20"] = c / c.shift(20) - 1
            b["past60"] = c / c.shift(60) - 1
            b["dd60"] = c / c.rolling(60, min_periods=20).max() - 1
            b["coin"] = coin; b["win"] = w; b["i"] = np.arange(len(b))
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            rows.append(b[["coin","win","i","year","wd","inreg","age","pos","gain","ret1",
                           "fwd1","fwd5","fwd10","fwd20","past10","past20","past60","dd60","forecast"]])
    df = pd.concat(rows, ignore_index=True)
    # coin mean daily return over all windows
    mean1 = df.groupby("coin")["ret1"].mean()
    df["drift"] = df["coin"].map(mean1)
    r = df[df["inreg"] & df["ret1"].notna()].copy()
    r["mkt"] = r["pos"] * r["drift"]
    r["timing"] = r["gain"] - r["mkt"]
    out["book on regime coin-days"] = pd.Series({
        "coin-days": len(r), "mean gain bps": r["gain"].mean()*1e4,
        "market part bps": r["mkt"].mean()*1e4, "timing part bps": r["timing"].mean()*1e4,
        "hold mean bps": r["ret1"].mean()*1e4, "mean pos": r["pos"].mean(),
        "t gain": stats.ttest_1samp(r["gain"], 0).statistic})
    out["by coin"] = r.groupby("coin").agg(n=("gain","size"), gain_bps=("gain", lambda x: x.mean()*1e4),
        sum_gain=("gain","sum"), hold_bps=("ret1", lambda x: x.mean()*1e4), pos=("pos","mean"))
    out["by window"] = r.groupby("win").agg(n=("gain","size"), sum_gain=("gain","sum"),
        hold_sum=("ret1","sum"), coins=("coin","nunique"))
    out["by year"] = r.groupby("year").agg(n=("gain","size"), sum_gain=("gain","sum"), hold_sum=("ret1","sum"))
    # top days concentration
    s = r.sort_values("gain", ascending=False)["gain"]
    out["concentration"] = pd.Series({"total": s.sum(), "top10": s.head(10).sum(), "top20": s.head(20).sum(),
                                      "bottom10": s.tail(10).sum()})
    # age buckets: forward returns (overlapping, descriptive) and daily gain
    r["ageb"] = pd.cut(r["age"], [0, 20, 40, 60, 90, 150, 1000])
    out["by age bucket"] = r.groupby("ageb", observed=True).agg(n=("ret1","size"), fwd1_bps=("ret1", lambda x: x.mean()*1e4),
        fwd5=("fwd5","mean"), fwd20=("fwd20","mean"), pos=("pos","mean"), gain_bps=("gain", lambda x: x.mean()*1e4))
    # past-move buckets: what grades the next 5 days
    for col in ["past10", "past20", "dd60"]:
        q = r.dropna(subset=[col, "fwd5"]).copy()
        q["b"] = pd.qcut(q[col], 4, duplicates="drop")
        out[f"by {col} quartile"] = q.groupby("b", observed=True).agg(n=("fwd5","size"), fwd1_bps=("ret1", lambda x: x.mean()*1e4),
            fwd5=("fwd5","mean"), fwd10=("fwd10","mean"), fwd20=("fwd20","mean"))
    # non-overlapping grid correlation of age with forward returns at horizons
    res = {}
    for h in (5, 10, 20):
        g = r[(r["i"] % h == 0)].dropna(subset=[f"fwd{h}"])
        g = g.assign(ex=g[f"fwd{h}"] - g["coin"].map(df.groupby("coin")[f"fwd{h}"].mean()))
        for col in ["age", "past10", "past20", "dd60"]:
            gg = g.dropna(subset=[col])
            if len(gg) > 10:
                lr = stats.linregress(gg[col], gg["ex"])
                res[(h, col)] = {"n": len(gg), "slope": lr.slope, "t": lr.slope/lr.stderr, "mean_ex": gg["ex"].mean()}
    out["grid regressions"] = pd.DataFrame(res).T
    return out
