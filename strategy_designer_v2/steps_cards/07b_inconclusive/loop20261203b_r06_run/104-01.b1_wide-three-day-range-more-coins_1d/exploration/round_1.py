def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        for H in [1, 3, 5, 10]:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - H, H):
                    rs.append(c[i + H] / c[i] - 1)
            drift[(coin, H)] = np.mean(rs) if rs else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            rng = b["high"] - b["low"]
            r3 = b["high"].rolling(3).max() - b["low"].rolling(3).min()
            m20 = rng.rolling(20).mean()
            ratio = r3 / m20
            r1 = rng / m20
            c = b["close"].values
            n = len(b)
            inreg = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            ts = pd.to_datetime(b["timestamp"])
            ret3 = b["close"] / b["close"].shift(3) - 1
            for i in range(0, n, 5):
                if not inreg.iloc[i] or np.isnan(ratio.iloc[i]):
                    continue
                d = {"coin": coin, "win": w, "year": ts.iloc[i].year, "day": ts.iloc[i].normalize(),
                     "ratio": ratio.iloc[i], "r1": r1.iloc[i], "fc": b["forecast"].iloc[i], "ret3": ret3.iloc[i]}
                for H in [1, 3, 5, 10]:
                    d[f"x{H}"] = (c[i + H] / c[i] - 1 - drift[(coin, H)]) if i + H < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    out = {}
    out["n_cases"] = len(df)

    def slope_t(sub, x, y):
        s = sub.dropna(subset=[x, y])
        if len(s) < 10: return (len(s), np.nan, np.nan)
        X = s[x] - s[x].mean(); b = (X * (s[y] - s[y].mean())).sum() / (X ** 2).sum()
        res = s[y] - s[y].mean() - b * X
        g = (X * res).groupby(s["day"]).sum()
        G = len(g); se = np.sqrt((g ** 2).sum() * G / (G - 1)) / (X ** 2).sum()
        return (len(s), b, b / se)

    hz = []
    for H in [1, 3, 5, 10]:
        for x in ["ratio", "r1", "fc"]:
            n, b, t = slope_t(df, x, f"x{H}")
            hz.append({"H": H, "x": x, "n": n, "slope": b, "t": t})
    out["slopes_by_horizon"] = pd.DataFrame(hz)
    df["q"] = pd.qcut(df["ratio"], 5, labels=False)
    out["x5_by_ratio_quintile"] = df.groupby("q").agg(n=("x5", "count"), mean_x5=("x5", "mean"), mean_x10=("x10", "mean"),
                                                      mean_x3=("x3", "mean"), ratio=("ratio", "mean"))
    out["by_coin"] = pd.DataFrame([dict(zip(["n", "slope", "t"], slope_t(g, "ratio", "x5")), coin=k, mean_x5=g["x5"].mean()) for k, g in df.groupby("coin")])
    out["by_year"] = pd.DataFrame([dict(zip(["n", "slope", "t"], slope_t(g, "ratio", "x5")), year=k, mean_x5=g["x5"].mean()) for k, g in df.groupby("year")])
    df["dir"] = np.where(df["ret3"] > 0, "up3", "down3")
    out["by_3day_direction"] = pd.DataFrame([dict(zip(["n", "slope", "t"], slope_t(g, "ratio", "x5")), dir=k, mean_x5=g["x5"].mean()) for k, g in df.groupby("dir")])
    # partial: ratio beyond r1
    s = df.dropna(subset=["ratio", "r1", "x5"])
    import numpy.linalg as la
    X = np.column_stack([np.ones(len(s)), s["ratio"], s["r1"]])
    beta = la.lstsq(X, s["x5"].values, rcond=None)[0]
    out["multi_x5_beta_ratio_r1"] = f"{beta[1]:.5f}, {beta[2]:.5f}, corr ratio-r1 {s['ratio'].corr(s['r1']):.2f}"
    return out
