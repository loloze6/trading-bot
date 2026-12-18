def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            vol = r1.rolling(30).std()
            ts = pd.to_datetime(b["timestamp"])
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                              "z": (c / c.shift(2) - 1) / (vol * np.sqrt(2)),
                              "r1": r1, "day": ts.dt.floor("D"), "wd": ts.dt.weekday, "yr": ts.dt.year,
                              "reg": b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str),
                              "tr": b["regime_trend"].astype(str),
                              "alloc": b["postRebalance_current_allocation"].astype(float),
                              "pv": b["postRebalance_total_value"].astype(float)})
            d["f1"] = c.shift(-1) / c - 1
            for h in (5, 10):
                d[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(d)
    df = pd.concat(rows, ignore_index=True)
    out = {}

    def ctt(x, days):
        s = pd.Series(x).groupby(np.asarray(days)).sum()
        G = len(s)
        if G < 3: return np.nan, G
        se = np.sqrt(((s - pd.Series(x).mean() * pd.Series(1, index=range(len(x))).groupby(np.asarray(days)).sum()) ** 2).sum() * G / (G - 1)) / len(x)
        return pd.Series(x).mean() / se, G

    # large 2-day falls: continuation by trend regime, h5 and h10
    res = []
    for h in (5, 10):
        g = df[df["pos"] % h == 0].copy()
        g["ex"] = g[f"f{h}"] - g.groupby("coin")[f"f{h}"].transform("mean")
        g = g.dropna(subset=["z", "ex"])
        for key, sub in [("all", g)] + [(t, g[g["tr"] == t]) for t in ["rising", "falling", "choppy"]] + [(r, g[g["reg"] == r]) for r in ["falling calm", "falling agitated", "rising agitated", "rising calm", "choppy calm", "choppy agitated"]]:
            for lab, m in [("z<-1", sub["z"] < -1), ("z>1", sub["z"] > 1)]:
                s = sub[m]
                if len(s) < 5: continue
                t, G = ctt(s["ex"].values, s["day"].values)
                res.append([h, key, lab, len(s), G, s["ex"].mean(), t])
            # graded slope on falls only (z<0)
    out["big 2d moves excess"] = pd.DataFrame(res, columns=["h", "reg", "bin", "n", "days", "mean_ex", "t_day"])

    # weekday next-day across regimes (every bar counted once at h=1)
    df["ex1"] = df["f1"] - df.groupby("coin")["f1"].transform("mean")
    wdr = []
    for key, sub in [("all", df)] + [(r, df[df["reg"] == r]) for r in ["choppy agitated", "rising agitated", "falling calm"]]:
        for wd in range(7):
            s = sub[(sub["wd"] == wd)].dropna(subset=["ex1"])
            t, G = ctt(s["ex1"].values, s["day"].values)
            wdr.append([key, wd, len(s), s["ex1"].mean(), t])
    out["weekday next day excess"] = pd.DataFrame(wdr, columns=["reg", "wd", "n", "mean", "t"])
    ca = df[(df["reg"] == "choppy agitated") & (df["wd"] == 1)].dropna(subset=["ex1"])
    out["chopagit tuesday by coin"] = ca.groupby("coin")["ex1"].agg(["count", "mean"])
    out["chopagit tuesday by year"] = ca.groupby("yr")["ex1"].agg(["count", "mean"])

    # book w4 loss: which coin, allocation size
    w4 = df[df["win"] == "w4"]
    out["w4 alloc"] = w4.groupby("coin")["alloc"].describe()
    # position gain per regime and per alloc sign
    df["gain"] = df["alloc"] * df["f1"]
    act = df[df["alloc"] != 0]
    out["position gain by coin"] = act.groupby("coin")["gain"].agg(["count", "mean", "sum"])
    return out
