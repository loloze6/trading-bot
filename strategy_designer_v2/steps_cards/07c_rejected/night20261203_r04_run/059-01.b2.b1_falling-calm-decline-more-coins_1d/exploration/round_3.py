def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r = c.pct_change()
            sd30 = r.rolling(30, min_periods=20).std()
            b["z5"] = (c / c.shift(5) - 1) / (sd30 * np.sqrt(5))
            b["z3"] = (c / c.shift(3) - 1) / (sd30 * np.sqrt(3))
            b["z7"] = (c / c.shift(7) - 1) / (sd30 * np.sqrt(7))
            b["z14"] = (c / c.shift(14) - 1) / (sd30 * np.sqrt(14))
            fall = (b["regime_trend"] == "falling").astype(int)
            grp = (fall != fall.shift()).cumsum()
            b["age"] = fall.groupby(grp).cumsum()
            b["pos"] = np.arange(len(b)); b["coin"] = coin; b["win"] = w
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            for h in [3, 5, 10]:
                b["f%d" % h] = c.shift(-h) / c - 1
            rows.append(b[["coin", "win", "year", "pos", "z3", "z5", "z7", "z14", "age", "regime_trend", "regime_agitation", "f3", "f5", "f10"]])
    A = pd.concat(rows, ignore_index=True)
    out = {}
    drift = {h: A[A.pos % h == 0].groupby("coin")["f%d" % h].mean() for h in [3, 5, 10]}
    fc = A[(A.regime_trend == "falling") & (A.regime_agitation == "calm")]
    tt = lambda x: x.mean() / x.std() * np.sqrt(len(x)) if len(x) > 1 else np.nan
    res = []
    for h in [3, 5, 10]:
        g = fc[fc.pos % h == 0].copy()
        g["ex"] = g["f%d" % h] - g.coin.map(drift[h])
        for v in ["z3", "z5", "z7", "z14"]:
            for side in ["all", "neg"]:
                s = g.dropna(subset=[v, "ex"])
                if side == "neg": s = s[s[v] < 0]
                if len(s) < 10: continue
                lr = stats.linregress(s[v], s.ex)
                res.append({"h": h, "var": v, "side": side, "n": len(s), "slope": lr.slope, "t": lr.slope / lr.stderr,
                            "mean_ex": s.ex.mean(), "mean_total": s["f%d" % h].mean()})
    out["short-lookback grading (falling calm)"] = pd.DataFrame(res)
    g = fc[fc.pos % 5 == 0].copy(); g["ex"] = g.f5 - g.coin.map(drift[5])
    s = g.dropna(subset=["z5", "ex"]).copy()
    s["q"] = pd.qcut(s.z5, 4)
    out["5d ex/total by z5 quartile"] = s.groupby("q").agg(n=("ex", "size"), ex=("ex", "mean"), t=("ex", tt), total=("f5", "mean"))
    neg = s[s.z5 < 0]
    out["z5<0 5d ex by year"] = neg.groupby("year").agg(n=("ex", "size"), ex=("ex", "mean"), total=("f5", "mean"))
    out["z5<0 5d ex by coin"] = neg.groupby("coin").agg(n=("ex", "size"), ex=("ex", "mean"), total=("f5", "mean"))
    yr = []
    for y, sy in s.groupby("year"):
        if len(sy) >= 8:
            lr = stats.linregress(sy.z5, sy.ex); yr.append({"year": y, "n": len(sy), "slope": lr.slope, "t": lr.slope / lr.stderr})
    out["z5 slope by year"] = pd.DataFrame(yr)
    g["ab"] = pd.cut(g.age, [0, 20, 40, 60, 80, 200])
    out["5d ex/total by falling age"] = g.groupby("ab").agg(n=("ex", "size"), ex=("ex", "mean"), t=("ex", tt), total=("f5", "mean"))
    return out
