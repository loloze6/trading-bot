def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd = r1.rolling(30).std()
            sd3 = (c / c.shift(3) - 1).rolling(90).std()
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "z": r1 / sd, "ret30": c / c.shift(30) - 1,
                               "ret30z": (c / c.shift(30) - 1) / (sd * np.sqrt(30)),
                               "ret60": c / c.shift(60) - 1,
                               "f3": c.shift(-3) / c - 1, "f7": c.shift(-7) / c - 1,
                               "vol30": sd, "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                               "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                               "yr": pd.to_datetime(b["timestamp"]).dt.year})
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)

    def ct(s, days):
        d = pd.DataFrame({"d": days, "v": s - s.mean()}).groupby("d")["v"].sum()
        g = len(d)
        if g < 3: return np.nan
        se = np.sqrt((d ** 2).sum() * g / (g - 1)) / len(s)
        return s.mean() / se

    res = {}
    for h, col in [(3, "f3"), (7, "f7")]:
        G = A[A["pos"] % h == 0].copy()
        G["ex"] = G[col] - G["coin"].map(G.groupby("coin")[col].mean())
        G = G.dropna(subset=["ex", "ret30z", "z"])
        # graded momentum: slope of ex on ret30z, clustered t of sign-product
        G["sig"] = np.sign(G["ret30z"]) * np.minimum(np.abs(G["ret30z"]), 3) / 3
        G["gain"] = G["sig"] * G["ex"]
        res[f"mom30z_h{h}"] = pd.DataFrame([{"n": len(G), "days": G["day"].nunique(),
                                             "mean_gain%": 100 * G["gain"].mean(), "t": ct(G["gain"], G["day"])}])
        out = []
        for k, g in G.groupby(pd.qcut(G["ret30z"], 5), observed=True):
            out.append({"grp": str(k), "n": len(g), "mean_ex%": 100 * g["ex"].mean(), "t": ct(g["ex"], g["day"])})
        res[f"ret30z_quint_h{h}"] = pd.DataFrame(out)
        out = []
        for k, g in G.groupby("yr"):
            out.append({"yr": k, "n": len(g), "mean_gain%": 100 * g["gain"].mean(), "t": ct(g["gain"], g["day"])})
        res[f"mom_by_year_h{h}"] = pd.DataFrame(out)
    # falling month down days graded
    G = A[A["pos"] % 3 == 0].copy()
    G["ex"] = G["f3"] - G["coin"].map(G.groupby("coin")["f3"].mean())
    G = G.dropna(subset=["ex", "z", "ret30"])
    fd = G[(G.ret30 < 0) & (G.z < 0)]
    fd = fd.assign(gain=-np.minimum(-fd["z"], 3) / 3 * fd["ex"])
    res["fall_down_graded_short"] = pd.DataFrame([{"n": len(fd), "days": fd["day"].nunique(),
                                                   "mean_gain%": 100 * fd["gain"].mean(), "t": ct(fd["gain"], fd["day"])}])
    # saturday
    s = G[G.wd == 5]
    res["sat_by_year"] = s.groupby("yr")["ex"].agg(["count", "mean"])
    return res
