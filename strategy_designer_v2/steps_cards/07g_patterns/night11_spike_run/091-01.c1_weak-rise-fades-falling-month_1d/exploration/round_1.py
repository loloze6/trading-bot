def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd = r1.rolling(30).std()
            ret30 = c / c.shift(30) - 1
            ret60 = c / c.shift(60) - 1
            ret3p = c / c.shift(3) - 1
            rng = (b["high"] - b["low"]) / c
            clpos = (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
            f3 = c.shift(-3) / c - 1
            f1 = c.shift(-1) / c - 1
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "r1": r1, "z": r1 / sd, "ret30": ret30, "ret60": ret60, "ret3p": ret3p,
                               "rngz": rng / sd, "clpos": clpos, "f3": f3, "f1": f1,
                               "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                               "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                               "fc": b["forecast"]})
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    G = A[A["pos"] % 3 == 0].copy()
    drift = G.groupby("coin")["f3"].mean()
    G["ex"] = G["f3"] - G["coin"].map(drift)
    G = G.dropna(subset=["ex", "z", "ret30"])

    def ct(s, days):
        d = pd.DataFrame({"d": days, "v": s - s.mean()}).groupby("d")["v"].sum()
        g = len(d)
        if g < 3: return np.nan
        se = np.sqrt((d ** 2).sum() * g / (g - 1)) / len(s)
        return s.mean() / se

    def tab(sub, key):
        out = []
        for k, g in sub.groupby(key, observed=True):
            out.append({"grp": str(k), "n": len(g), "days": g["day"].nunique(),
                        "mean_ex%": 100 * g["ex"].mean(), "t": ct(g["ex"], g["day"])})
        return pd.DataFrame(out)

    G["zb"] = pd.cut(G["z"], [-np.inf, -2, -1, -0.3, 0, 0.5, 1, 2, np.inf])
    G["trend"] = np.where(G["ret30"] < 0, "fall30", "rise30")
    res = {}
    res["fall30_by_z"] = tab(G[G.trend == "fall30"], "zb")
    res["rise30_by_z"] = tab(G[G.trend == "rise30"], "zb")
    G["r30b"] = pd.qcut(G["ret30"], 5)
    res["by_ret30_quint"] = tab(G, "r30b")
    up = G[(G.trend == "fall30") & (G.z > 0)]
    res["fall_up_by_clpos"] = tab(up, pd.cut(up["clpos"], [0, 0.33, 0.66, 1.0001]))
    res["fall_up_by_rngz"] = tab(up, pd.qcut(up["rngz"], 3))
    G["r60t"] = pd.cut(G["ret60"], [-np.inf, -0.1, 0.1, np.inf], labels=["falling", "choppy", "rising"])
    res["by_r60_and_zsign"] = tab(G.dropna(subset=["r60t"]), ["r60t", np.sign(G.dropna(subset=["r60t"])["z"])])
    res["by_weekday"] = tab(G, "wd")
    res["fall30_by_ret3p"] = tab(G[G.trend == "fall30"], pd.qcut(G[G.trend == "fall30"]["ret3p"], 5))
    # book
    D = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            D.append(d.assign(coin=coin, win=w))
    D = pd.concat(D, ignore_index=True)
    bd = D.groupby(["win", "day"])["book_return"].mean().dropna()
    res["book_by_window"] = bd.groupby(level=0).agg(["count", "mean", "std"]).assign(sh=lambda x: x["mean"] / x["std"] * np.sqrt(365))
    return res
