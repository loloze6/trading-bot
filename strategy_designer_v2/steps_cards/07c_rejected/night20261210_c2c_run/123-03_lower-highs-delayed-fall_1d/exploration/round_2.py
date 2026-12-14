def explore(data):
    import pandas as pd, numpy as np
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            h = b["high"].values; l = b["low"].values; c = b["close"].values
            n = len(b)
            run = np.zeros(n, int); ll = np.zeros(n, int)
            for i in range(1, n):
                run[i] = run[i-1] + 1 if h[i] < h[i-1] else 0
                ll[i] = ll[i-1] + 1 if (h[i] < h[i-1] and l[i] < l[i-1]) else 0
            fa = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            for i in range(n):
                if not fa[i]:
                    continue
                rec = {"coin": coin, "w": w, "pos": i, "run": run[i], "ll": ll[i],
                       "year": pd.Timestamp(b["timestamp"].iloc[i]).year}
                for hh in (3, 7):
                    rec[f"r{hh}"] = c[i+hh]/c[i]-1 if i+hh < n else np.nan
                rec["r1to7"] = c[i+7]/c[i+1]-1 if i+7 < n else np.nan
                k = run[i]
                rec["hdrop"] = h[i]/h[i-k]-1 if k > 0 else 0.0
                rec["p10"] = c[i]/c[i-10]-1 if i >= 10 else np.nan
                rec["dist20"] = c[i]/h[max(0, i-19):i+1].max()-1
                rows.append(rec)
    d = pd.DataFrame(rows)
    out = {}
    out["FA days per coin"] = d.groupby("coin").size()
    out["FA days per year"] = d.groupby("year").size()
    out["share of FA days with r7>0 (overlapping)"] = round(float((d.r7.dropna() > 0).mean()), 3)
    def tt(x):
        x = x.dropna()
        return pd.Series({"n": len(x), "mean%": x.mean()*100,
                          "t": x.mean()/(x.std(ddof=1)/np.sqrt(len(x))) if len(x) > 2 else np.nan})
    s7 = d[d.pos % 7 == 0]
    out["7grid r7 by ll run (lower highs AND lower lows)"] = s7.groupby(s7.ll.clip(upper=3))["r7"].apply(tt).unstack().round(3)
    out["7grid r1to7 by run>=2"] = s7.groupby(s7.run >= 2)["r1to7"].apply(tt).unstack().round(3)
    out["7grid r7 by coin"] = s7.groupby("coin")["r7"].apply(tt).unstack().round(3)
    out["7grid r7 by year"] = s7.groupby("year")["r7"].apply(tt).unstack().round(3)
    dd = d.dropna(subset=["r7", "p10"]).copy()
    dd["p10q"] = pd.qcut(dd.p10, 4, labels=["q1 deepest", "q2", "q3", "q4 up"])
    out["overlap r7 by prior 10d return quartile"] = dd.groupby("p10q")["r7"].agg(["mean", "count"]).assign(mean=lambda x: x["mean"]*100).round(2)
    dd["dq"] = pd.qcut(dd.dist20, 4, labels=["q1 far below high", "q2", "q3", "q4 near high"])
    out["overlap r7 by dist to 20d high quartile"] = dd.groupby("dq")["r7"].agg(["mean", "count"]).assign(mean=lambda x: x["mean"]*100).round(2)
    rr = dd[dd.run > 0].copy()
    if len(rr) > 20:
        rr["hq"] = pd.qcut(rr.hdrop, 3, labels=["deep highs drop", "mid", "shallow"])
        out["overlap r7 by depth of highs drop in run"] = rr.groupby("hq")["r7"].agg(["mean", "count"]).assign(mean=lambda x: x["mean"]*100).round(2)
    return out
