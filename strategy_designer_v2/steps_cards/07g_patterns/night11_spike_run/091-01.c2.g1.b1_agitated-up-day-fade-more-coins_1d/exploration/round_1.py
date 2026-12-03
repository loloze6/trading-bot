def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            d = pd.DataFrame({"coin": coin, "win": w})
            d["pos"] = np.arange(len(b))
            d["ret1"] = r
            d["vol30"] = r.rolling(30, min_periods=20).std()
            d["z"] = r / d["vol30"].shift(1)
            d["tr60"] = c / c.shift(60) - 1
            d["tr30"] = c / c.shift(30) - 1
            d["f1"] = c.shift(-1) / c - 1
            d["f3"] = c.shift(-3) / c - 1
            rng = (b["high"] - b["low"]).astype(float)
            d["cloc"] = ((c - b["low"]) / rng).where(rng > 0)
            d["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday.values
            d["yr"] = pd.to_datetime(b["timestamp"]).dt.year.values
            d["alloc"] = b["postRebalance_current_allocation"].astype(float).values
            d["fc"] = b["forecast"].astype(float).values
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    drift1 = D.groupby("coin")["f1"].mean()
    D["u1"] = D["f1"] - D["coin"].map(drift1)
    g3 = D[D["pos"] % 3 == 0].copy()
    drift3 = g3.groupby("coin")["f3"].mean()
    g3["u3"] = g3["f3"] - g3["coin"].map(drift3)
    D["trend"] = np.where(D["tr60"] > .1, "rising", np.where(D["tr60"] < -.1, "falling", "choppy"))
    g3["trend"] = np.where(g3["tr60"] > .1, "rising", np.where(g3["tr60"] < -.1, "falling", "choppy"))

    def agg(df, key, col):
        def f(x):
            x = x.dropna()
            n = len(x)
            return pd.Series({"n": n, "mean%": 100 * x.mean(),
                              "t": x.mean() / (x.std() / np.sqrt(n)) if n > 2 else np.nan})
        return df.groupby(key)[col].apply(f).unstack()

    D["zq"] = pd.qcut(D["z"], 5, labels=False)
    g3["zq"] = pd.qcut(g3["z"], 5, labels=False)
    D["cq"] = pd.qcut(D["cloc"], 5, labels=False)
    g3["cq"] = pd.qcut(g3["cloc"], 5, labels=False)
    out = {}
    out["u1 by z quintile"] = agg(D, "zq", "u1")
    out["u1 by trend x zq"] = agg(D, ["trend", "zq"], "u1")
    out["u3 by trend x zq"] = agg(g3, ["trend", "zq"], "u3")
    out["u1 by close loc q"] = agg(D, "cq", "u1")
    out["u3 by trend x close loc q"] = agg(g3, ["trend", "cq"], "u3")
    out["u1 by weekday"] = agg(D, "wd", "u1")
    out["u1 by coin x trend"] = agg(D, ["coin", "trend"], "u1")
    D["vq"] = D.groupby("coin")["vol30"].transform(lambda x: pd.qcut(x, 3, labels=False, duplicates="drop"))
    out["u1 by vol tercile"] = agg(D, "vq", "u1")
    # book
    act = D[D["alloc"] < 0]
    act = act.assign(gain=-act["f1"])
    out["short gain by year"] = agg(act, "yr", "gain")
    out["short gain by zq"] = agg(act, "zq", "gain")
    return out
