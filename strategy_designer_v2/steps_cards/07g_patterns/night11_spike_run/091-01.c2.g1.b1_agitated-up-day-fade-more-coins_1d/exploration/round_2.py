def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float).reset_index(drop=True)
            r = c.pct_change()
            d = pd.DataFrame(index=range(len(b)))
            d["coin"] = coin
            d["win"] = w
            d["pos"] = np.arange(len(b))
            d["ret1"] = r.values
            vol30 = r.rolling(30, min_periods=20).std()
            d["vol30"] = vol30.values
            d["z"] = (r / vol30.shift(1)).values
            d["tr60"] = (c / c.shift(60) - 1).values
            d["f1"] = (c.shift(-1) / c - 1).values
            d["f3"] = (c.shift(-3) / c - 1).values
            hi = b["high"].astype(float).values
            lo = b["low"].astype(float).values
            rng = hi - lo
            cl = c.values
            d["cloc"] = np.where(rng > 0, (cl - lo) / np.where(rng > 0, rng, 1), np.nan)
            ts = pd.to_datetime(b["timestamp"])
            d["wd"] = ts.dt.weekday.values
            d["yr"] = ts.dt.year.values
            d["alloc"] = b["postRebalance_current_allocation"].astype(float).values
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D["u1"] = D["f1"] - D["coin"].map(D.groupby("coin")["f1"].mean())
    D["trend"] = np.where(D["tr60"] > .1, "rising", np.where(D["tr60"] < -.1, "falling", "choppy"))
    D.loc[D["tr60"].isna(), "trend"] = "na"
    g3 = D[D["pos"] % 3 == 0].copy()
    g3["u3"] = g3["f3"] - g3["coin"].map(g3.groupby("coin")["f3"].mean())

    def agg(df, key, col):
        x = df.dropna(subset=[col])
        g = x.groupby(key)[col]
        out = pd.DataFrame({"n": g.count(), "mean%": 100 * g.mean(), "sd": g.std()})
        out["t"] = out["mean%"] / 100 / (out["sd"] / np.sqrt(out["n"]))
        return out.drop(columns="sd").round(3)

    for df in (D, g3):
        df["zq"] = pd.qcut(df["z"], 5, labels=False)
        df["cq"] = pd.qcut(df["cloc"], 5, labels=False)
    out = {}
    out["u1 by trend x zq"] = agg(D, ["trend", "zq"], "u1")
    out["u3 by trend x zq"] = agg(g3, ["trend", "zq"], "u3")
    out["u1 by trend x close loc q"] = agg(D, ["trend", "cq"], "u1")
    out["u3 by trend x close loc q"] = agg(g3, ["trend", "cq"], "u3")
    out["u1 by weekday"] = agg(D, "wd", "u1")
    D["vq"] = D.groupby("coin")["vol30"].transform(lambda x: pd.qcut(x, 3, labels=False, duplicates="drop"))
    out["u1 by trend x vol tercile"] = agg(D, ["trend", "vq"], "u1")
    act = D[D["alloc"] < 0].copy()
    act["gain"] = -act["f1"]
    out["short gain by year"] = agg(act, "yr", "gain")
    out["short gain by coin"] = agg(act, "coin", "gain")
    out["short gain by zq"] = agg(act, "zq", "gain")
    out["short gain by cq"] = agg(act, "cq", "gain")
    # book's extreme days
    dd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            dd.append(x[["book_return", "coin_return"]].assign(coin=coin))
    B = pd.concat(dd, ignore_index=True).dropna()
    B = B[B["book_return"] != 0]
    lo_, hi_ = B["book_return"].quantile([.05, .95])
    out["book extreme days"] = pd.DataFrame({
        "n": [int((B.book_return <= lo_).sum()), int((B.book_return >= hi_).sum())],
        "mean book%": [100 * B.book_return[B.book_return <= lo_].mean(), 100 * B.book_return[B.book_return >= hi_].mean()],
        "mean coin%": [100 * B.coin_return[B.book_return <= lo_].mean(), 100 * B.coin_return[B.book_return >= hi_].mean()]},
        index=["worst 5%", "best 5%"]).round(3)
    return out
