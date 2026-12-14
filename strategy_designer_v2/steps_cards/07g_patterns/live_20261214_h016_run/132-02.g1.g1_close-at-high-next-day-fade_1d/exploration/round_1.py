def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, ws in bars.items():
        allret = []
        for w, b in ws.items():
            c = b["close"].values
            allret.append(pd.Series(c).pct_change().dropna())
        mu1 = pd.concat(allret).mean()
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"]; r1 = c.pct_change()
            sd = r1.rolling(20, min_periods=10).std()
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "z1": r1 / sd,
                "z3": (c / c.shift(3) - 1) / (sd * np.sqrt(3)),
                "z10": (c / c.shift(10) - 1) / (sd * np.sqrt(10)),
                "vr": b["volume"] / b["volume"].rolling(20, min_periods=10).mean(),
                "clv": (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan),
                "rng": (b["high"] - b["low"]) / c / sd,
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "ca": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated"),
                "alloc": b["postRebalance_current_allocation"],
            })
            for h in (1, 3, 5):
                df[f"f{h}"] = c.shift(-h) / c - 1 - mu1 * h
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    A = D[D.ca].copy()
    out = {"n_ca_coin_days": int(len(A))}
    def tq(col, h, q=3):
        X = A.dropna(subset=[col, f"f{h}"])
        X = X[X.pos % h == 0]
        X = X.assign(g=pd.qcut(X[col].rank(method="first"), q, labels=False))
        g = X.groupby("g")[f"f{h}"].agg(["mean", "count", "std"])
        g["t"] = g["mean"] / (g["std"] / np.sqrt(g["count"]))
        top = X[X.g == q - 1][f"f{h}"]; bot = X[X.g == 0][f"f{h}"]
        g.loc["top-bot t", "t"] = stats.ttest_ind(top, bot, equal_var=False).statistic
        return g.round(4)
    for col in ["z1", "z3", "z10", "vr", "clv", "rng"]:
        for h in (1, 3, 5):
            out[f"{col}_h{h}"] = tq(col, h)
    # sharp rally x volume
    X = A.dropna(subset=["z1", "vr", "f3"])
    X = X[X.pos % 3 == 0]
    X = X.assign(up=pd.qcut(X.z1.rank(method="first"), 3, labels=False),
                 hv=pd.qcut(X.vr.rank(method="first"), 2, labels=False))
    out["z1tercile_x_volhalf_f3"] = X.groupby(["up", "hv"])["f3"].agg(["mean", "count"]).round(4)
    out["weekday_f1"] = A.groupby("wd")["f1"].agg(["mean", "count"]).round(4)
    out["by_window_f1_mean"] = A.groupby("win")["f1"].agg(["mean", "count"]).round(4)
    return out
