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
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float)
            r = c / c.shift(1) - 1
            sd = r.rolling(20).std()
            s30 = r.rolling(30).std()
            # agitation: percentile of today's 30d swing among available past (up to 365) values
            pct = s30.rolling(365, min_periods=60).apply(lambda a: (a <= a[-1]).mean(), raw=True)
            df = pd.DataFrame({
                "coin": coin, "win": w,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "z": r / sd, "sd": sd,
                "trend": c / c.shift(60) - 1,
                "pct": pct,
                "clpos": (c - l) / (h - l).replace(0, np.nan),
                "f1": c.shift(-1) / c - 1,
                "f2": c.shift(-2) / c.shift(-1) - 1,
                "f3": c.shift(-3) / c - 1,
            })
            df["x1"] = df["f1"] - cmean
            df["x2"] = df["f2"] - cmean
            df["x3"] = df["f3"] - 3 * cmean
            df["sx2"] = df["x2"] / df["sd"]
            df["sx3"] = df["x3"] / (df["sd"] * np.sqrt(3))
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
                rec["n"] = n; rec["days"] = nd; rec[cc + "_mean%"] = mu * 100; rec[cc + "_t"] = t
            out.append(rec)
        return pd.DataFrame(out)

    D["trendg"] = pd.cut(D["trend"], [-9, -0.1, 0.1, 99], labels=["falling", "choppy", "rising"])
    D["agitg"] = np.where(D["pct"] > 0.5, "agit", np.where(D["pct"].notna(), "calm", "na"))
    res = {}
    up = D[D["z"] >= 2].copy()
    res["z>=2 by trend x agit (pct)"] = table(up, ["trendg", "agitg"])
    F = D[D["trendg"] == "falling"]
    FC = F[F["agitg"] == "calm"]
    FC2 = FC.copy(); FC2["zb"] = pd.cut(FC2["z"], [-99, -2, 0, 1, 2, 3, 99])
    res["falling calm by z"] = table(FC2, "zb", cols=("x2", "x3"))
    # graded: correlation z vs scaled day2 in falling calm, z>0 and z>=1
    out = {}
    for nm, sub in [("falling calm z>0", FC[FC["z"] > 0]), ("falling calm z>=1", FC[FC["z"] >= 1]),
                    ("falling all z>0", F[F["z"] > 0]), ("all z>0", D[D["z"] > 0])]:
        g = sub[["z", "sx2", "sx3"]].dropna()
        out[nm] = {"n": len(g), "corr z-sx2": g["z"].corr(g["sx2"]), "corr z-sx3": g["z"].corr(g["sx3"])}
    res["graded corr"] = pd.DataFrame(out).T
    # 3-day continuation after big rises, all trends: by z band and by window half
    up["zb"] = pd.cut(up["z"], [2, 2.5, 3, 4, 99])
    res["z>=2 x3 by z band"] = table(up, "zb", cols=("x3",))
    up["wnum"] = up["win"].str[1:].astype(int)
    up["half"] = np.where(up["wnum"] <= 12, "w1-w12", "w13-w18")
    res["z>=2 by window half"] = table(up, "half", cols=("x2", "x3"))
    fc_up = up[(up["trendg"] == "falling") & (up["agitg"] == "calm")]
    res["falling calm z>=2 by half"] = table(fc_up, "half", cols=("x2",))
    res["falling calm z>=2 by coin"] = table(fc_up, "coin", cols=("x2",))
    up["clb"] = pd.cut(up["clpos"], [0, 0.8, 1.01])
    res["z>=2 by close pos x trend"] = table(up, ["trendg", "clb"], cols=("x3",))
    return res
