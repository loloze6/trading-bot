def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        g_all = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; v = b["volume"]
            d = pd.DataFrame({
                "ts": pd.to_datetime(b["timestamp"]),
                "ret1": c / c.shift(1) - 1,
                "ret6p": c / c.shift(6) - 1,
                "ret30p": c / c.shift(30) - 1,
                "vr": v / v.shift(1).rolling(30).mean(),
                "fwd6": c.shift(-6) / c - 1,
                "fwd1": c.shift(-1) / c - 1,
                "clv": (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan),
                "rng": (b["high"] - b["low"]) / c.shift(1),
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
            })
            d["vol30"] = d["ret1"].rolling(30).std()
            d = d.iloc[::6]
            d["coin"] = coin; d["win"] = w
            g_all.append(d)
        g = pd.concat(g_all)
        g["drift"] = g["fwd6"].mean()
        g["ex"] = g["fwd6"] - g["drift"]
        g["usual"] = g["fwd6"].std()
        rows.append(g)
    D = pd.concat(rows).dropna(subset=["ex", "ret1", "vr"])
    D["day"] = D["ts"].dt.floor("D")
    D["hour"] = D["ts"].dt.hour
    D["wd"] = D["ts"].dt.weekday
    D["year"] = D["ts"].dt.year
    D["up"] = D["ret1"] > 0
    D["r1z"] = D["ret1"] / D["vol30"]

    def stat(x):
        n = len(x)
        if n < 20:
            return pd.Series({"n": n, "mean%": np.nan, "t": np.nan, "days": 0})
        m = x["ex"].mean()
        s = x.assign(dv=x["ex"] - m).groupby("day")["dv"].sum()
        se = np.sqrt((s ** 2).sum()) / n
        return pd.Series({"n": n, "mean%": 100 * m, "t": m / se if se > 0 else np.nan, "days": s.size,
                          "strength": (x["ex"] / x["usual"]).mean()})

    out = {}
    D["vrq"] = pd.qcut(D["vr"], 8, labels=False)
    out["by vr octile x up"] = D.groupby(["vrq", "up"]).apply(stat).unstack("up")
    D["r1q"] = pd.qcut(D["r1z"], 10, labels=False)
    out["by ret1 z decile"] = D.groupby("r1q").apply(stat)
    H = D[D["vr"] >= 1.5]
    out["heavy: by ret1 z decile"] = H.groupby(pd.qcut(H["r1z"], 6, labels=False)).apply(stat)
    HU = H[H["up"]]
    out["heavy up: by trend"] = HU.groupby("trend").apply(stat)
    out["heavy up: by agit"] = HU.groupby("agit").apply(stat)
    out["heavy up: by clv tercile"] = HU.groupby(pd.qcut(HU["clv"], 3, labels=False)).apply(stat)
    out["heavy up: by ret30p tercile"] = HU.groupby(pd.qcut(HU["ret30p"], 3, labels=False)).apply(stat)
    out["heavy up: by hour"] = HU.groupby("hour").apply(stat)
    out["heavy up: by year"] = HU.groupby("year").apply(stat)
    HD = H[~H["up"]]
    out["heavy down: by trend"] = HD.groupby("trend").apply(stat)
    out["heavy down: by agit"] = HD.groupby("agit").apply(stat)
    out["heavy down: by ret1 z tercile"] = HD.groupby(pd.qcut(HD["r1z"], 3, labels=False)).apply(stat)
    out["all: by trend x agit"] = D.groupby(["trend", "agit"]).apply(stat)
    out["all: by ret30p decile"] = D.groupby(pd.qcut(D["ret30p"], 10, labels=False)).apply(stat)
    out["all: by hour"] = D.groupby("hour").apply(stat)
    out["all: by weekday"] = D.groupby("wd").apply(stat)
    return out
