def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        allret = []
        for w, b in wins.items():
            c = b["close"].astype(float).reset_index(drop=True)
            allret.append((c.shift(-1) / c - 1).dropna())
        cmean = pd.concat(allret).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); o = b["open"].astype(float)
            h = b["high"].astype(float); l = b["low"].astype(float)
            r = c / c.shift(1) - 1
            sd = r.rolling(20).std()
            z = r / sd
            df = pd.DataFrame({
                "coin": coin, "win": w,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "z": z, "sd": sd,
                "trend": c / c.shift(60) - 1,
                "agit": r.rolling(30).std() / r.rolling(90).std(),
                "clpos": (c - l) / (h - l).replace(0, np.nan),
                "rng": (h - l) / c.shift(1) / sd,
                "f1": c.shift(-1) / c - 1,
                "f2": c.shift(-2) / c.shift(-1) - 1,
                "f3": c.shift(-3) / c - 1,
                "alloc": b["postRebalance_current_allocation"].astype(float),
            })
            df["x1"] = df["f1"] - cmean
            df["x2"] = df["f2"] - cmean
            df["x3"] = df["f3"] - 3 * cmean
            df["sx1"] = df["x1"] / df["sd"]
            df["sx2"] = df["x2"] / df["sd"]
            df["wd"] = df["day"].dt.weekday
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)

    def ct(s, days):
        m = pd.DataFrame({"v": s, "d": days}).dropna()
        if len(m) < 5: return (len(m), np.nan, np.nan, 0)
        mu = m["v"].mean()
        g = (m["v"] - mu).groupby(m["d"]).sum()
        nD = len(g)
        se = np.sqrt((g ** 2).sum() * nD / max(nD - 1, 1)) / len(m)
        return (len(m), mu, mu / se if se > 0 else np.nan, nD)

    def table(sub, key, cols=("x1", "x2", "x3")):
        out = []
        for k, g in sub.groupby(key, observed=True):
            rec = {"group": str(k)}
            for cc in cols:
                n, mu, t, nd = ct(g[cc], g["day"])
                rec["n"] = n; rec[cc + "_mean%"] = mu * 100; rec[cc + "_t"] = t
            out.append(rec)
        return pd.DataFrame(out)

    D["trendg"] = pd.cut(D["trend"], [-9, -0.1, 0.1, 99], labels=["falling", "choppy", "rising"])
    D["zb"] = pd.cut(D["z"], [-99, -3, -2, -1, 0, 1, 2, 3, 99])
    D["agitg"] = np.where(D["agit"] > 1, "agit", "calm")
    res = {}
    res["z bucket, all"] = table(D, "zb")
    F = D[D["trendg"] == "falling"]
    res["z bucket, falling"] = table(F, "zb")
    C = D[D["trendg"] == "choppy"]
    res["z bucket, choppy"] = table(C, "zb")
    R = D[D["trendg"] == "rising"]
    res["z bucket, rising"] = table(R, "zb")
    big_dn = D[D["z"] <= -2]
    res["z<=-2 by trend x agit"] = table(big_dn, ["trendg", "agitg"])
    big_up = D[D["z"] >= 2]
    res["z>=2 by trend x agit"] = table(big_up, ["trendg", "agitg"])
    big_up["clb"] = pd.cut(big_up["clpos"], [0, 0.5, 0.8, 1.01])
    res["z>=2 by close position"] = table(big_up, "clb")
    big_dn["clb"] = pd.cut(big_dn["clpos"], [-0.01, 0.2, 0.5, 1.01])
    res["z<=-2 by close position"] = table(big_dn, "clb")
    res["weekday, all"] = table(D, "wd", cols=("x1",))
    D["sdq"] = D.groupby("coin")["sd"].transform(lambda s: pd.qcut(s, 4, labels=False, duplicates="drop"))
    res["vol quartile, all"] = table(D, "sdq", cols=("x1", "x3"))
    # day-2 after day-1 confirmation in falling big rises
    fb = F[F["z"] >= 2].copy()
    fb["d1"] = np.where(fb["f1"] > 0, "day1 up", "day1 down")
    res["falling z>=2: day2 by day1 sign"] = table(fb, "d1", cols=("x2",))
    # correlation of z with scaled next return by trend
    cor = {}
    for k, g in D.groupby("trendg", observed=True):
        gg = g[["z", "sx1", "sx2"]].dropna()
        cor[str(k)] = {"corr z-next1": gg["z"].corr(gg["sx1"]), "corr z-next2": gg["z"].corr(gg["sx2"]), "n": len(gg)}
    res["corr by trend"] = pd.DataFrame(cor).T
    return res
