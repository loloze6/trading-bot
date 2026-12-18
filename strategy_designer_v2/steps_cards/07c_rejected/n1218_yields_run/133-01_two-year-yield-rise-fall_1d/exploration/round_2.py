def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            y2 = df["us_2y_yield"].astype(float).values
            y10 = df["us_10y_yield"].astype(float).values
            f = df["debug_info.components.y2_change.post_pipeline_value"].values
            ts = pd.to_datetime(df["timestamp"])
            n = len(df)
            for i in range(n):
                r = {"coin": coin, "w": w, "i": i, "date": ts.iloc[i].normalize(), "year": ts.iloc[i].year,
                     "f": f[i], "trend": df["regime_trend"].iloc[i], "agit": df["regime_agitation"].iloc[i]}
                for h in (10, 20, 40):
                    r[f"r{h}"] = c[i+h]/c[i]-1 if i+h < n else np.nan
                r["past20"] = c[i]/c[i-20]-1 if i >= 20 else np.nan
                r["dy2"] = y2[i]-y2[i-20] if i >= 20 else np.nan
                r["dy10"] = y10[i]-y10[i-20] if i >= 20 else np.nan
                r["curve_chg"] = r["dy10"]-r["dy2"] if i >= 20 else np.nan
                rows.append(r)
    d = pd.DataFrame(rows)
    drifts = {h: d[d["i"] % h == 0].dropna(subset=[f"r{h}"]).groupby("coin")[f"r{h}"].mean() for h in (10, 20, 40)}
    def slope(sub, xcol, h):
        col = f"r{h}"
        sub = sub.dropna(subset=[xcol, col])
        sub = sub[sub["i"] % h == 0]
        if len(sub) < 20: return {"slope": np.nan, "t": np.nan, "n": len(sub), "dates": 0}
        yv = sub[col] - sub["coin"].map(drifts[h])
        x = sub[xcol]; xm = x - x.mean()
        b = (xm*(yv - yv.mean())).sum()/(xm**2).sum()
        e = yv - yv.mean() - b*xm
        sc = (xm*e).groupby(sub["date"]).sum(); G = len(sc)
        se = np.sqrt((sc**2).sum()*G/(G-1))/(xm**2).sum()
        return {"slope": b, "t": b/se, "n": len(sub), "dates": G}
    out = {}
    res = []
    for name, sub in [("all", d), ("f>0 (yield fell)", d[d["f"] > 0]), ("f<0 (yield rose)", d[d["f"] < 0])]:
        for h in (10, 20, 40):
            res.append({"set": name, "h": h, **slope(sub, "f", h)})
    out["by side"] = pd.DataFrame(res)
    res = []
    for ag in ("agitated", "calm"):
        for h in (10, 20, 40):
            res.append({"agit": ag, "h": h, **slope(d[d["agit"] == ag], "f", h)})
    out["agit by horizon"] = pd.DataFrame(res)
    res = []
    for tr in ("falling", "rising", "choppy"):
        for h in (10, 40):
            res.append({"trend": tr, "h": h, **slope(d[d["trend"] == tr], "f", h)})
    out["trend by horizon"] = pd.DataFrame(res)
    res = []
    for x in ("dy2", "dy10", "curve_chg", "past20"):
        for h in (20, 40):
            res.append({"x": x, "h": h, **slope(d, x, h)})
    out["raw signals (slope of fwd ret on x)"] = pd.DataFrame(res)
    # agitated: mean drift-removed r20 by sign of forecast, by date
    g = d[(d["i"] % 20 == 0)].dropna(subset=["f", "r20"]).copy()
    g["ex"] = g["r20"] - g["coin"].map(drifts[20])
    g["sgn"] = np.sign(g["f"])
    t = g.groupby(["agit", "sgn"])["ex"].agg(["mean", "count"])
    out["excess r20 by agit and forecast sign"] = t
    out["excess r20 by year and sign"] = g.groupby(["year", "sgn"])["ex"].agg(["mean", "count"])
    return out
