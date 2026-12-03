def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            f3 = c.shift(-3) / c - 1
            allr.append(f3.iloc[::3])
            hi30 = c.rolling(30, min_periods=10).max()
            lo30 = c.rolling(30, min_periods=10).min()
            r1 = c.pct_change()
            df = pd.DataFrame({
                "coin": coin, "win": w,
                "f3": f3, "f1": c.shift(-1) / c - 1,
                "depth": c / hi30 - 1,
                "pos30": (c - lo30) / (hi30 - lo30),
                "r1": r1, "r3": c / c.shift(3) - 1, "r10": c / c.shift(10) - 1,
                "vol20": r1.rolling(20).std(),
                "rng": (b["high"] - b["low"]) / c,
                "clv": (c - b["low"]) / (b["high"] - b["low"]),
                "volr": b["volume"] / b["volume"].rolling(20).mean(),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "fc": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm"),
                "pos": b["postRebalance_current_allocation"],
            })
            df["rngr"] = df["rng"] / df["rng"].rolling(20).mean()
            df["vol_ratio"] = df["vol20"] / r1.rolling(120, min_periods=60).std()
            # days in regime run
            g = (df["fc"] != df["fc"].shift()).cumsum()
            df["age"] = df.groupby(g).cumcount()
            df["grid"] = (np.arange(len(df)) % 3 == 0)
            rows.append(df)
        drift[coin] = pd.concat(allr).mean()
    d = pd.concat(rows, ignore_index=True)
    d["drift"] = d["coin"].map(drift)
    s = d[d.fc & d.grid & d.f3.notna()].copy()
    s["u"] = s["f3"] - s["drift"]
    out = {"n_grid_fc": len(s), "mean_f3": s.f3.mean(), "mean_u": s.u.mean(),
           "t_u": stats.ttest_1samp(s.u, 0).statistic}
    def grp(col, q=4):
        x = s.dropna(subset=[col]).copy()
        x["b"] = pd.qcut(x[col], q, labels=False, duplicates="drop")
        r = x.groupby("b").agg(lo=(col, "min"), hi=(col, "max"), n=("u", "size"), mu=("u", "mean"), sd=("u", "std"))
        r["t"] = r.mu / (r.sd / np.sqrt(r.n))
        top, bot = x[x.b == x.b.max()].u, x[x.b == 0].u
        r.loc["top-bot", "mu"] = top.mean() - bot.mean()
        r.loc["top-bot", "t"] = stats.ttest_ind(top, bot, equal_var=False).statistic
        return r.round(4)
    for col in ["depth", "pos30", "r1", "r3", "r10", "vol20", "rngr", "clv", "volr", "vol_ratio", "age"]:
        out["by_" + col] = grp(col)
    wd = s.groupby("wd").u.agg(["size", "mean", "std"]); wd["t"] = wd["mean"] / (wd["std"] / np.sqrt(wd["size"]))
    out["by_weekday"] = wd.round(4)
    yr = s.copy(); yr["year"] = pd.to_datetime(d.loc[s.index, "f3"].index.map(lambda i: 0)).year if False else 0
    out["by_coin"] = s.groupby("coin").u.agg(["size", "mean"]).round(4)
    out["by_win"] = s.groupby("win").u.agg(["size", "mean"]).round(4)
    # book on falling calm days
    bk = []
    for coin, wins in data["days"].items():
        for w, dd in wins.items():
            bk.append(dd.assign(coin=coin, win=w))
    out["n_days_rows"] = sum(len(x) for x in bk)
    return out
