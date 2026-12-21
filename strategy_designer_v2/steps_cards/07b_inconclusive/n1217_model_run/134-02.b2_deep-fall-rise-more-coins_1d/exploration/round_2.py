def explore(data):
    import pandas as pd, numpy as np
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            s20 = r.rolling(20, min_periods=20).std()
            df = pd.DataFrame({
                "coin": coin, "w": w, "wn": int(w[1:]),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "r": r, "fall": (-r).clip(lower=0) / s20,
                "fc": b["forecast"].astype(float),
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "f1": c.shift(-1) / c - 1,
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    drift = d.dropna(subset=["f1"]).groupby("coin")["f1"].mean()
    d["x1"] = d["f1"] - d["coin"].map(drift)
    d = d.dropna(subset=["x1"])

    def wstat(g, wcol=None):
        g = g.dropna(subset=["x1"])
        if len(g) < 5:
            return pd.Series({"n": len(g), "days": np.nan, "mean%": np.nan, "t_day": np.nan})
        wt = g[wcol] if wcol else pd.Series(1.0, index=g.index)
        m = (g["x1"] * wt).sum() / wt.sum()
        dev = (wt * (g["x1"] - m)).groupby(g["day"]).sum()
        G = len(dev)
        se = np.sqrt((dev ** 2).sum() * G / (G - 1)) / wt.sum()
        return pd.Series({"n": len(g), "days": G, "mean%": m * 100, "t_day": m / se})

    out = {}
    act = d[d["fc"] > 0]
    out["fc>0 weighted, all"] = wstat(act, "fc").to_frame().T
    out["fc>0 weighted by agitation"] = act.groupby("agit").apply(lambda g: wstat(g, "fc"))
    out["fc>0 weighted by trend"] = act.groupby("trend").apply(lambda g: wstat(g, "fc"))
    act = act.copy()
    act["half"] = np.where(act["wn"] <= 9, "w1-9", "w10-18")
    out["fc>0 weighted by agitation x half"] = act.groupby(["agit", "half"]).apply(lambda g: wstat(g, "fc"))
    falls = d[d["fall"] > 0].dropna(subset=["fall"]).copy()
    falls["q"] = pd.qcut(falls["fall"], 5, labels=False)
    out["raw fall quintile, day t"] = falls.groupby("q").apply(wstat)
    out["raw fall weighted, by agitation"] = falls.groupby("agit").apply(lambda g: wstat(g, "fall"))
    falls["half"] = np.where(falls["wn"] <= 9, "w1-9", "w10-18")
    out["raw fall weighted, agit x half"] = falls.groupby(["agit", "half"]).apply(lambda g: wstat(g, "fall"))
    ag = falls[falls["agit"] == "agitated"].copy()
    ag["q"] = pd.qcut(ag["fall"], 3, labels=False)
    out["agitated: fall tercile"] = ag.groupby("q").apply(wstat)
    out["corr forecast vs raw fall (fc>0)"] = float(act[["fc", "fall"]].corr().iloc[0, 1])
    out["agitated weighted by window"] = falls[falls["agit"] == "agitated"].groupby("w").apply(lambda g: wstat(g, "fall"))
    return out
