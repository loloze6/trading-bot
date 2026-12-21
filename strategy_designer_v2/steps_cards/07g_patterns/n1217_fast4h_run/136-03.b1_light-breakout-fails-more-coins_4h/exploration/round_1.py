def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            d = df.reset_index(drop=True).copy()
            c = d["close"].astype(float); h = d["high"].astype(float); v = d["volume"].astype(float)
            d["vr"] = v / v.shift(1).rolling(30).mean()
            d["brk"] = c / h.shift(1).rolling(6).max() - 1
            d["r1"] = c.pct_change()
            d["vol30"] = d["r1"].rolling(30).std()
            d["z1"] = d["r1"] / d["vol30"].shift(1)
            d["rng"] = (h - d["low"].astype(float)) / c
            d["pos"] = (c - d["low"]) / (h - d["low"]).replace(0, np.nan)
            d["ret6"] = c / c.shift(6) - 1
            for H in (3, 6, 18):
                d[f"f{H}"] = c.shift(-H) / c - 1
                d[f"g{H}"] = (np.arange(len(d)) % H) == 0
            d["coin"] = coin; d["win"] = w
            d["day"] = pd.to_datetime(d["timestamp"]).dt.floor("D")
            d["hour"] = pd.to_datetime(d["timestamp"]).dt.hour
            d["wd"] = pd.to_datetime(d["timestamp"]).dt.weekday
            rows.append(d[["coin","win","day","hour","wd","vr","brk","r1","z1","rng","pos","ret6","vol30",
                           "f3","f6","f18","g3","g6","g18","regime_trend","regime_agitation"]])
    A = pd.concat(rows, ignore_index=True)
    for H in (3, 6, 18):
        drift = A[A[f"g{H}"]].groupby("coin")[f"f{H}"].mean()
        A[f"x{H}"] = A[f"f{H}"] - A["coin"].map(drift)

    def stat(sub, H):
        s = sub[sub[f"g{H}"]].dropna(subset=[f"x{H}"])
        n = len(s)
        if n < 30: return pd.Series({"n": n, "mean%": np.nan, "t": np.nan})
        S = s.groupby("day")[f"x{H}"].sum(); G = len(S)
        se = np.sqrt(G/(G-1)*(S**2).sum())/n
        return pd.Series({"n": n, "days": G, "mean%": 100*s[f"x{H}"].mean(), "t": s[f"x{H}"].mean()/se})

    out = {}
    B = A[A["brk"] > 0].copy()
    B["vrq"] = pd.qcut(B["vr"], 5, labels=False)
    B["brkq"] = pd.qcut(B["brk"], 5, labels=False)
    for H in (3, 6, 18):
        out[f"breakout by volume quintile h{H}"] = B.groupby("vrq").apply(lambda s: stat(s, H))
    out["breakout by depth quintile h6"] = B.groupby("brkq").apply(lambda s: stat(s, 6))
    out["breakout depth x vol (h6, light<1 vs heavy)"] = B.assign(heavy=B["vr"]>1).groupby(["brkq","heavy"]).apply(lambda s: stat(s, 6))
    out["breakout by regime h6"] = B.groupby(["regime_trend","regime_agitation"]).apply(lambda s: stat(s, 6))
    A["zq"] = pd.qcut(A["z1"], 10, labels=False, duplicates="drop")
    out["all bars by 4h move z decile h6"] = A.groupby("zq").apply(lambda s: stat(s, 6))
    out["all bars by 4h move z decile h18"] = A.groupby("zq").apply(lambda s: stat(s, 18))
    A["volq"] = A.groupby("coin")["vol30"].transform(lambda x: pd.qcut(x, 5, labels=False, duplicates="drop"))
    out["all bars by vol level h18"] = A.groupby("volq").apply(lambda s: stat(s, 18))
    out["all bars by hour h3"] = A.groupby("hour").apply(lambda s: stat(s, 3))
    out["all bars by weekday h6"] = A.groupby("wd").apply(lambda s: stat(s, 6))
    out["all bars by regime h18"] = A.groupby(["regime_trend","regime_agitation"]).apply(lambda s: stat(s, 18))
    A["vrq"] = pd.qcut(A["vr"], 5, labels=False)
    A["dir"] = np.sign(A["r1"])
    out["all bars vol quintile x bar direction h6"] = A.groupby(["vrq","dir"]).apply(lambda s: stat(s, 6))
    return out
