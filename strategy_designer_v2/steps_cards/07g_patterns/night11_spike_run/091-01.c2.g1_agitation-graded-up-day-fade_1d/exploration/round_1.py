def explore(data):
    import pandas as pd, numpy as np
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(30, min_periods=30).std()
            vr = sd / sd.rolling(365, min_periods=120).mean()
            d = pd.DataFrame({
                "coin": coin, "win": w, "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "pos": np.arange(len(b)),
                "r": r, "z": r / sd, "sd": sd, "vr": vr,
                "t60": c / c.shift(60) - 1, "t30": c / c.shift(30) - 1,
                "f1": c.shift(-1) / c - 1, "f3": c.shift(-3) / c - 1,
                "rng": (b["high"] - b["low"]) / c,
                "clpos": (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan),
                "alloc": b["postRebalance_current_allocation"].astype(float),
            })
            d["wd"] = d["day"].dt.weekday
            d["yr"] = d["day"].dt.year
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    drift1 = D.groupby("coin")["f1"].mean()
    D["u1"] = D["f1"] - D["coin"].map(drift1)
    g3 = D[D["pos"] % 3 == 0]
    drift3 = g3.groupby("coin")["f3"].mean()
    D["u3"] = D["f3"] - D["coin"].map(drift3)

    def tclust(s, days):
        x = pd.DataFrame({"v": s, "d": days}).dropna()
        if len(x) < 5: return (np.nan, np.nan, len(x))
        p = x.groupby("d")["v"].sum()
        n = len(x); m = x["v"].mean()
        se = np.sqrt((p - p.mean() * 0 - m * x.groupby("d").size()).pow(2).sum()) / n
        return (m, m / se if se > 0 else np.nan, n)

    def tab(sub, col, by):
        out = []
        for k, g in sub.groupby(by, observed=True):
            m, t, n = tclust(g[col], g["day"])
            out.append({"grp": str(k), "mean_%": m * 100, "t": t, "n": n})
        return pd.DataFrame(out)

    D["zb"] = pd.cut(D["z"], [-99, -2, -1, -0.3, 0, 0.3, 1, 2, 99])
    D["prof"] = np.where(D["t60"] < -0.10, "fall", np.where(D["t60"] > 0.10, "rise", "chop"))
    D["ag"] = np.where(D["vr"] >= 1, "ag", "calm")
    fall = D[D["prof"] == "fall"]
    g3f = fall[fall["pos"] % 3 == 0]
    res = {
        "fall_u1_by_z": tab(fall, "u1", "zb"),
        "fall_u3_by_z_grid3": tab(g3f, "u3", "zb"),
        "all_u1_by_z": tab(D, "u1", "zb"),
        "u1_by_prof_ag": tab(D, "u1", ["prof", "ag"]),
        "u1_by_weekday": tab(D, "u1", "wd"),
        "fall_up_u1_by_clpos": tab(fall[fall["z"] > 0], "u1", pd.cut(fall.loc[fall["z"] > 0, "clpos"], [0, .33, .66, 1.01])),
        "fall_u1_by_rng_q": tab(fall, "u1", pd.qcut(fall["rng"] / fall["sd"], 4)),
        "u1_short_cases_by_year": tab(D[D["alloc"] < 0], "u1", "yr"),
        "n_by_coin": D.groupby("coin").size(),
    }
    return res
