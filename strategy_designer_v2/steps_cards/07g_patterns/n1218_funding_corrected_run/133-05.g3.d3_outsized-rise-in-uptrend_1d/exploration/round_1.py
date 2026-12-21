def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    coin_means = {}
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(c)
            for i in range(0, n - H, H):
                allr.append(c[i + H] / c[i] - 1)
        coin_means[coin] = (np.mean(allr), np.std(allr)) if allr else (np.nan, np.nan)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r1 = c.pct_change()
            mabs = r1.abs().rolling(20).mean()
            sc = r1 / mabs
            r20 = c / c.shift(20) - 1
            r60 = c / c.shift(60) - 1
            vol20 = r1.rolling(20).std()
            fwd = c.shift(-H) / c - 1
            fwd1 = c.shift(-1) / c - 1
            ts = pd.to_datetime(b["timestamp"])
            for i in range(0, len(b) - H, H):
                rows.append(dict(coin=coin, w=w, sc=sc.iloc[i], r1=r1.iloc[i], r20=r20.iloc[i], r60=r60.iloc[i],
                                 vol20=vol20.iloc[i], fwd=fwd.iloc[i], tr=b["regime_trend"].iloc[i],
                                 ag=b["regime_agitation"].iloc[i], wd=ts.iloc[i].dayofweek,
                                 yr=ts.iloc[i].year, day=ts.iloc[i].normalize(),
                                 alloc=b["postRebalance_current_allocation"].iloc[i]))
    df = pd.DataFrame(rows).dropna(subset=["sc", "r20", "fwd"])
    df["ex"] = df.apply(lambda r: r["fwd"] - coin_means[r["coin"]][0], axis=1)
    df["exs"] = df.apply(lambda r: r["ex"] / coin_means[r["coin"]][1], axis=1)

    def summ(g):
        x = g["ex"]
        n = len(x)
        return pd.Series(dict(n=n, mean_ex=x.mean(), t=x.mean() / (x.std() / np.sqrt(n)) if n > 2 else np.nan,
                              share_up=(g["fwd"] > 0).mean()))
    out = {}
    df["scb"] = pd.cut(df["sc"], [-99, -2, -1, -0.3, 0.3, 1, 2, 99])
    df["r20s"] = np.where(df["r20"] > 0, "r20+", "r20-")
    out["by_scaled_day_and_r20sign"] = df.groupby(["r20s", "scb"]).apply(summ)
    df["r20q"] = pd.qcut(df["r20"], 5, labels=False)
    out["by_r20_quintile"] = df.groupby("r20q").apply(summ)
    df["r60q"] = pd.qcut(df["r60"], 5, labels=False)
    out["by_r60_quintile"] = df.dropna(subset=["r60"]).groupby("r60q").apply(summ)
    out["by_regime"] = df.groupby(["tr", "ag"]).apply(summ)
    up = df[(df["sc"] > 0) & (df["r20"] > 0)]
    out["updays_r20pos_by_regime"] = up.groupby(["tr", "ag"]).apply(summ)
    dn = df[(df["sc"] < -1)]
    out["bigdown_by_regime"] = dn.groupby(["tr"]).apply(summ)
    out["by_weekday"] = df.groupby("wd").apply(summ)
    df["volq"] = df.groupby("coin")["vol20"].transform(lambda s: pd.qcut(s, 3, labels=False, duplicates="drop"))
    out["by_vol_tercile_and_r20sign"] = df.groupby(["volq", "r20s"]).apply(summ)
    # book daily by regime
    drows = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            b = data["bars"][coin][w]
            reg = b[["regime_trend", "regime_agitation"]].reset_index(drop=True)
            d = d.reset_index(drop=True).copy()
            d["tr"] = reg["regime_trend"].shift(1).values[:len(d)] if len(reg) == len(d) else np.nan
            d["ag"] = reg["regime_agitation"].shift(1).values[:len(d)] if len(reg) == len(d) else np.nan
            d["coin"] = coin
            drows.append(d)
    D = pd.concat(drows)
    out["book_daily_by_prev_regime"] = D.groupby(["tr", "ag"]).agg(n=("book_return", "count"),
                                                                    book_bps=("book_return", lambda s: s.mean() * 1e4),
                                                                    coin_bps=("coin_return", lambda s: s.mean() * 1e4))
    return out
