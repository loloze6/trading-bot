def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 3
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - H, H)
            allr += list(c[idx + H] / c[idx] - 1)
        drift[coin] = np.mean(allr) if allr else 0.0
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]
            r1 = c.pct_change()
            sd = r1.rolling(30, min_periods=20).std()
            b["s1"] = r1 / sd
            b["s3"] = (c / c.shift(3) - 1) / (sd * np.sqrt(3))
            b["s10"] = (c / c.shift(10) - 1) / (sd * np.sqrt(10))
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            b["clv"] = (c - b["low"]) / rng
            b["rngs"] = (rng / c.shift(1)) / sd
            b["vol"] = b["volume"] / b["volume"].rolling(20, min_periods=10).mean()
            b["sdr"] = sd / r1.rolling(90, min_periods=40).std()
            b["dist20"] = (c / c.rolling(20).max() - 1) / sd
            b["fwd"] = c.shift(-H) / c - 1 - drift[coin]
            b["fwd1"] = c.shift(-1) / c - 1
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["fa"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    g = df[(df["pos"] % H == 0) & df["fa"]].dropna(subset=["fwd", "s1"])
    out = {"n grid cases FA": len(g), "mean excess fwd3 FA": g["fwd"].mean(),
           "t": stats.ttest_1samp(g["fwd"], 0).statistic}
    def bucket(col, q=5):
        x = g.dropna(subset=[col]).copy()
        x["b"] = pd.qcut(x[col], q, labels=False, duplicates="drop")
        t = x.groupby("b").agg(lo=(col, "min"), hi=(col, "max"), n=("fwd", "size"),
                               mean=("fwd", "mean"), sd=("fwd", "std"))
        t["t"] = t["mean"] / (t["sd"] / np.sqrt(t["n"]))
        rho, p = stats.spearmanr(x[col], x["fwd"])
        t["rho_all"] = rho; t["p_all"] = p
        return t.drop(columns="sd")
    for col in ["s1", "s3", "s10", "clv", "rngs", "vol", "sdr", "dist20"]:
        out["q_" + col] = bucket(col)
    # down days only
    d = g[g["s1"] < 0]
    for col in ["clv", "vol", "rngs", "s10", "sdr"]:
        x = d.dropna(subset=[col])
        rho, p = stats.spearmanr(x[col], x["fwd"])
        out["downday rho " + col] = f"rho {rho:.3f} p {p:.3f} n {len(x)}"
    wd = g.groupby("wd")["fwd"].agg(["size", "mean"])
    out["weekday"] = wd
    out["by year"] = g.groupby("year")["fwd"].agg(["size", "mean"])
    out["by coin"] = g.groupby("coin")["fwd"].agg(["size", "mean"])
    # book
    days = []
    for coin, wins in data["days"].items():
        for w, dd in wins.items():
            dd = dd.copy(); dd["coin"] = coin; days.append(dd)
    D = pd.concat(days, ignore_index=True).dropna(subset=["book_return"])
    D["wd"] = pd.to_datetime(D["day"]).dt.weekday
    out["book by weekday"] = D[D["book_return"] != 0].groupby("wd")["book_return"].agg(["size", "mean"])
    return out
