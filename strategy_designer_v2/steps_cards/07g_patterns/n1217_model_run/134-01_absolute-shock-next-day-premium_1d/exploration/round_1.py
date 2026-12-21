def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            s20 = r.rolling(20, min_periods=20).std()
            z = r / s20.shift(1)
            df = pd.DataFrame({
                "coin": coin, "win": w,
                "ts": pd.to_datetime(b["timestamp"]),
                "r": r, "z": z, "s20": s20,
                "n1": c.shift(-1) / c - 1,
                "n3": c.shift(-3) / c - 1,
                "n5": c.shift(-5) / c - 1,
                "pos": b["postRebalance_current_allocation"].astype(float),
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "rng": (b["high"] - b["low"]) / c,
                "clpos": (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan),
                "vol": b["volume"].astype(float),
            })
            df["volz"] = df["vol"] / df["vol"].rolling(20, min_periods=10).mean().shift(1)
            df["idx"] = np.arange(len(df))
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    mu = D.groupby("coin")["n1"].mean()
    D["x1"] = D["n1"] - D["coin"].map(mu)
    mu3 = D[D["idx"] % 3 == 0].groupby("coin")["n3"].mean()
    D["x3"] = D["n3"] - D["coin"].map(mu3)
    D["day"] = D["ts"].dt.floor("D")

    def dayt(sub, col):
        s = sub.dropna(subset=[col])
        if len(s) < 10:
            return pd.Series({"n": len(s), "mean%": np.nan, "t_day": np.nan})
        g = s.groupby("day")[col].sum()
        m = s[col].mean()
        # day-clustered t of the mean
        dev = (s[col] - m).groupby(s["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / len(s)
        return pd.Series({"n": len(s), "days": s["day"].nunique(), "mean%": 100 * m, "t_day": m / se})

    out = {}
    D["zb"] = pd.cut(D["z"], [-np.inf, -3, -2, -1, -0.5, 0, 0.5, 1, 2, 3, np.inf])
    out["next1 excess by signed z"] = D.groupby("zb", observed=True).apply(lambda s: dayt(s, "x1"))
    s3 = D[D["idx"] % 3 == 0]
    out["next3 excess by signed z (grid)"] = s3.groupby("zb", observed=True).apply(lambda s: dayt(s, "x3"))
    big = D[D["z"].abs() >= 2].copy()
    big["sgn"] = np.sign(big["z"])
    big["reg"] = big["trend"].astype(str) + " " + big["agit"].astype(str)
    out["|z|>=2 next1 by regime x sign"] = big.groupby(["reg", "sgn"]).apply(lambda s: dayt(s, "x1"))
    D["reg"] = D["trend"].astype(str) + " " + D["agit"].astype(str)
    out["all days next1 by regime"] = D.groupby("reg").apply(lambda s: dayt(s, "x1"))
    D["wd"] = D["ts"].dt.dayofweek
    out["next1 by weekday of signal day"] = D.groupby("wd").apply(lambda s: dayt(s, "x1"))
    big["clb"] = pd.cut(big["clpos"], [0, 0.25, 0.5, 0.75, 1.0], include_lowest=True)
    out["|z|>=2 next1 by sign x close position"] = big.groupby(["sgn", "clb"], observed=True).apply(lambda s: dayt(s, "x1"))
    big["vb"] = pd.qcut(big["volz"], 3, labels=["lowvol", "midvol", "hivol"])
    out["|z|>=2 next1 by sign x volume"] = big.groupby(["sgn", "vb"], observed=True).apply(lambda s: dayt(s, "x1"))
    # volatility level
    D["s20q"] = D.groupby("coin")["s20"].transform(lambda x: pd.qcut(x, 4, labels=False, duplicates="drop"))
    out["next1 by s20 quartile"] = D.groupby("s20q").apply(lambda s: dayt(s, "x1"))
    # book: largest gains/losses
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; dd.append(d)
    DD = pd.concat(dd)
    bk = DD.groupby("day")[["book_return", "coin_return"]].mean().dropna()
    q = bk["book_return"].quantile([0.02, 0.98])
    out["book extreme days"] = pd.DataFrame({
        "n": [(bk.book_return <= q.iloc[0]).sum(), (bk.book_return >= q.iloc[1]).sum()],
        "mean book%": [100 * bk.book_return[bk.book_return <= q.iloc[0]].mean(), 100 * bk.book_return[bk.book_return >= q.iloc[1]].mean()],
        "mean coin%": [100 * bk.coin_return[bk.book_return <= q.iloc[0]].mean(), 100 * bk.coin_return[bk.book_return >= q.iloc[1]].mean()],
    }, index=["worst2%", "best2%"])
    out["corr book vs coin daily"] = float(bk.corr().iloc[0, 1])
    return out
