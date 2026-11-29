def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    H = [1, 3, 5, 10]
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values; hi = df["high"].values; lo = df["low"].values
            rng = hi - lo
            loc = np.where(rng > 0, (hi - c) / np.where(rng > 0, rng, 1), np.nan)
            ret1 = np.r_[np.nan, c[1:] / c[:-1] - 1]
            falling = (df["regime"].values != "chop")
            ret5p = pd.Series(c).pct_change(5).values
            rngpct = rng / c
            yr = pd.to_datetime(df["timestamp"]).dt.year.values
            n = len(df)
            for h in H:
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, win=w, h=h, i=i, ts=df["timestamp"].iloc[i],
                                     fwd=c[i + h] / c[i] - 1, loc=loc[i], ret1=ret1[i],
                                     falling=falling[i], ret5p=ret5p[i], rngpct=rngpct[i], year=yr[i]))
    R = pd.DataFrame(rows)
    R["drift"] = R.groupby(["coin", "h"])["fwd"].transform("mean")
    R["unus"] = R["fwd"] - R["drift"]
    R["down"] = R["ret1"] < 0
    R["locbin"] = pd.cut(R["loc"], [-0.01, 0.25, 0.5, 0.75, 1.01], labels=["top", "upmid", "lowmid", "bottom"])

    def summ(g):
        x = g["unus"].dropna()
        d = g.groupby("ts")["unus"].sum()
        t = d.mean() / (d.std(ddof=1) / np.sqrt(len(d))) if len(d) > 2 else np.nan
        return pd.Series({"n": len(x), "days": len(d), "mean_unus_long": x.mean(),
                          "mean_total": g["fwd"].mean(), "t_day": t})

    out = {}
    sub = R[R["down"]]
    out["down days: falling x loc x h"] = sub.groupby(["h", "falling", "locbin"]).apply(summ).round(4)
    up = R[~R["down"] & R["ret1"].notna()]
    out["up days: falling x loc, h3"] = up[up.h == 3].groupby(["falling", "locbin"]).apply(summ).round(4)
    f3 = R[(R.h == 3) & R.falling & R.down & (R["loc"] >= 0.5)]
    out["falling low-close h3 by coin"] = f3.groupby("coin").apply(summ).round(4)
    out["falling low-close h3 by year"] = f3.groupby("year").apply(summ).round(4)
    f3b = f3.copy()
    f3b["dayret_q"] = pd.qcut(f3b["ret1"], 4, labels=["bigdown", "q2", "q3", "smalldown"])
    out["falling low-close h3 by day size"] = f3b.groupby("dayret_q").apply(summ).round(4)
    f3b["rng_q"] = pd.qcut(f3b["rngpct"], 4, labels=["narrow", "q2", "q3", "wide"])
    out["falling low-close h3 by range"] = f3b.groupby("rng_q").apply(summ).round(4)
    f3b["r5_q"] = pd.qcut(f3b["ret5p"], 4, labels=["fell5d_most", "q2", "q3", "fell5d_least"])
    out["falling low-close h3 by 5d ret"] = f3b.groupby("r5_q").apply(summ).round(4)
    fa = R[R.falling & R.down & R["loc"].notna()]
    cor = fa.groupby("h").apply(lambda g: pd.Series({"spearman_loc_unus": stats.spearmanr(g["loc"], g["unus"])[0], "n": len(g)}))
    out["falling down days: corr loc vs unus (long)"] = cor.round(4)
    return out
