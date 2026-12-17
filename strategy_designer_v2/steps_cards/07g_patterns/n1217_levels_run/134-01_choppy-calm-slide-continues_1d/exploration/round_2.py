def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            r20 = c / c.shift(20) - 1
            r60 = c / c.shift(60) - 1
            vol20 = r1.rolling(20).std()
            vol60 = r1.rolling(60).std()
            f10 = c.shift(-10) / c - 1
            f5 = c.shift(-5) / c - 1
            ts = pd.to_datetime(b["timestamp"])
            for i in range(0, len(b), 10):
                rows.append(dict(coin=coin, w=w, year=ts[i].year, trend=b["regime_trend"][i], agit=b["regime_agitation"][i],
                                 r20=r20[i], r60=r60[i], vr=vol20[i] / vol60[i] if vol60[i] else np.nan,
                                 z20=r20[i] / (vol20[i] * np.sqrt(20)) if vol20[i] else np.nan,
                                 f10=f10[i], f5=f5[i], day=ts[i].normalize()))
    g = pd.DataFrame(rows).dropna(subset=["f10"])
    g["ex"] = g["f10"] - g["coin"].map(g.groupby("coin")["f10"].mean())
    g["reg"] = g["trend"] + " " + g["agit"]

    def ct(s, days):
        d = pd.DataFrame({"v": s.values, "d": days.values}).groupby("d")["v"].sum()
        n = len(s); D = len(d)
        if n < 3 or D < 3: return np.nan
        se = np.sqrt((d ** 2).sum() * D / (D - 1)) / n
        return s.mean() / se

    def summ(df, by):
        res = []
        for k, s in df.groupby(by):
            res.append(dict(k=str(k), mean=s["ex"].mean(), n=len(s), days=s["day"].nunique(), t_day=ct(s["ex"], s["day"]),
                            share_pos=(s["ex"] > 0).mean()))
        return pd.DataFrame(res).round(4)

    out = {}
    out["by agitation, all"] = summ(g[g.agit != "unknown"], "agit")
    cal = g[g.agit == "calm"]
    out["calm by window: mean ex"] = cal.groupby("w")["ex"].agg(["mean", "count"]).round(4)
    out["calm by year"] = summ(cal, "year")
    out["calm by coin"] = summ(cal, "coin")
    out["calm by trend"] = summ(cal, "trend")
    ca = g[(g.trend == "choppy") & (g.agit == "agitated")].dropna(subset=["z20"])
    if len(ca) > 5:
        rr, p = stats.spearmanr(ca["z20"], ca["ex"])
        out["choppy agitated: spearman z20 vs ex"] = pd.DataFrame({"n": [len(ca)], "rho": [rr], "p": [p]}).round(4)
        ca = ca.copy(); ca["zb"] = pd.qcut(ca["z20"], 3, labels=["low", "mid", "high"])
        out["choppy agitated by z20 tercile"] = summ(ca, "zb")
    cc = g[(g.trend == "choppy") & (g.agit == "calm")].dropna(subset=["z20"]).copy()
    cc["zb"] = pd.qcut(cc["z20"], 3, labels=["low", "mid", "high"])
    out["choppy calm by z20 tercile"] = summ(cc, "zb")
    fc = g[(g.trend == "falling") & (g.agit == "calm")].dropna(subset=["r60"]).copy()
    fc["b"] = pd.qcut(fc["r60"], 3, labels=["deep", "mid", "shallow"])
    out["falling calm by r60 tercile"] = summ(fc, "b")
    gv = g[g.agit != "unknown"].dropna(subset=["vr"]).copy()
    gv["vb"] = pd.qcut(gv["vr"], 3, labels=["contracting", "mid", "expanding"])
    out["vol20/vol60 tercile x agitation"] = summ(gv, ["agit", "vb"])
    return out
