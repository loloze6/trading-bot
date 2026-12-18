def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            y = df["us_2y_yield"].values if "us_2y_yield" in df else None
            f = df["debug_info.components.y2_change.post_pipeline_value"].values
            ts = pd.to_datetime(df["timestamp"])
            n = len(df)
            for i in range(n):
                r = {"coin": coin, "w": w, "i": i, "date": ts.iloc[i].normalize(), "year": ts.iloc[i].year,
                     "f": f[i], "trend": df["regime_trend"].iloc[i], "agit": df["regime_agitation"].iloc[i]}
                for h in (5, 10, 20, 40):
                    r[f"r{h}"] = c[i+h]/c[i]-1 if i+h < n else np.nan
                r["past20"] = c[i]/c[i-20]-1 if i >= 20 else np.nan
                rows.append(r)
    d = pd.DataFrame(rows)
    out = {}
    def slope(sub, col, h):
        sub = sub.dropna(subset=["f", col])
        sub = sub[sub["i"] % h == 0]
        if len(sub) < 20: return (np.nan, np.nan, len(sub), 0)
        drift = d.dropna(subset=[col])
        drift = drift[drift["i"] % h == 0].groupby("coin")[col].mean()
        yv = sub[col] - sub["coin"].map(drift)
        x = sub["f"]; xm = x - x.mean()
        b = (xm*(yv - yv.mean())).sum()/(xm**2).sum()
        e = yv - yv.mean() - b*xm
        sc = (xm*e).groupby(sub["date"]).sum()
        G = len(sc)
        se = np.sqrt((sc**2).sum()*G/(G-1))/(xm**2).sum()
        return (b, b/se, len(sub), G)
    hz = []
    for h in (5, 10, 20, 40):
        b, t, n, G = slope(d, f"r{h}", h)
        hz.append({"h": h, "slope": b, "t": t, "n": n, "dates": G})
    b, t, n, G = slope(d.rename(columns={"r20": "x"}).assign(r20=d["past20"]), "r20", 20)
    hz.append({"h": "past20 (same span)", "slope": b, "t": t, "n": n, "dates": G})
    out["by horizon (slope of fwd ret on forecast)"] = pd.DataFrame(hz)
    def grp(key):
        res = []
        for k, sub in d.groupby(key):
            b, t, n, G = slope(sub, "r20", 20)
            res.append({key: k, "slope20": b, "t": t, "n": n, "dates": G})
        return pd.DataFrame(res)
    out["by coin"] = grp("coin")
    out["by year"] = grp("year")
    out["by trend"] = grp("trend")
    out["by agit"] = grp("agit")
    g = d[d["i"] % 20 == 0].dropna(subset=["f", "r20"]).copy()
    g["bin"] = pd.cut(g["f"], [-21, -10, -5, -1, 1, 5, 10, 21])
    out["r20 by forecast bin"] = g.groupby("bin")["r20"].agg(["mean", "median", "count"])
    g["bin2"] = pd.cut(g["f"], [-21, -10, -5, -1, 1, 5, 10, 21])
    g5 = d[d["i"] % 5 == 0].dropna(subset=["f", "r5"]).copy()
    g5["bin"] = pd.cut(g5["f"], [-21, -10, -5, -1, 1, 5, 10, 21])
    out["r5 by forecast bin"] = g5.groupby("bin")["r5"].agg(["mean", "count"])
    out["past20 by forecast bin"] = g.groupby("bin")["past20"].agg(["mean", "count"])
    return out
