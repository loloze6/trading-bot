def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd20 = r1.rolling(20).std()
            z1 = r1 / sd20
            r2 = c / c.shift(2) - 1
            ma2 = r2.abs().rolling(20).mean()
            rec = r2 / ma2            # recovery since fall day (if fall was 2 ago)
            fall2ago = z1.shift(2)
            r5 = c / c.shift(5) - 1
            z5 = r5 / (sd20 * np.sqrt(5))
            r20b = c / c.shift(20) - 1
            f20 = c.shift(-20) / c - 1
            f5 = c.shift(-5) / c - 1
            f1 = c.shift(-1) / c - 1
            rng = (b["high"] - b["low"]) / c
            clpos = (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
            vol = b["volume"].astype(float)
            vrel = vol / vol.rolling(20).mean()
            d = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(len(b)),
                              "trend": b["regime_trend"], "agit": b["regime_agitation"],
                              "z1": z1, "fall2ago": fall2ago, "rec": rec, "z5": z5,
                              "r20b": r20b / (sd20 * np.sqrt(20)),
                              "f20": f20, "f5": f5, "f1": f1, "clpos": clpos, "vrel": vrel,
                              "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                              "alloc": b["postRebalance_current_allocation"],
                              "fc": b["forecast"]})
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    A["reg"] = A["trend"].astype(str) + " " + A["agit"].astype(str)
    drift20 = A[A.pos % 20 == 0].groupby("coin")["f20"].mean()
    A["x20"] = A["f20"] - A["coin"].map(drift20)
    drift5 = A[A.pos % 5 == 0].groupby("coin")["f5"].mean()
    A["x5"] = A["f5"] - A["coin"].map(drift5)
    A["cell20"] = A["pos"] // 20
    out = {}

    def summ(g, col="x20"):
        g = g.dropna(subset=[col])
        if len(g) < 3:
            return pd.Series({"n": len(g), "mean": np.nan, "t": np.nan})
        m = g[col].mean(); s = g[col].std(ddof=1)
        return pd.Series({"n": len(g), "mean": m, "t": m / (s / np.sqrt(len(g)))})

    # 1: regimes unconditional, non-overlapping 20
    g20 = A[A.pos % 20 == 0]
    out["x20 by regime (grid)"] = g20.groupby("reg").apply(summ)
    g5 = A[A.pos % 5 == 0]
    out["x5 by regime (grid)"] = g5.groupby("reg").apply(lambda g: summ(g, "x5"))

    # 2: sharp-fall events 2 days ago, by regime and recovery bucket, dedup per 20-cell
    ev = A[A.fall2ago <= -2].copy()
    ev = ev.drop_duplicates(["coin", "w", "cell20"])
    ev["recb"] = pd.cut(ev["rec"], [-np.inf, -1, 0, 1, np.inf])
    out["sharpfall+2d: x20 by regime"] = ev.groupby("reg").apply(summ)
    fc = ev[ev.reg == "falling calm"]
    out["falling calm sharpfall: x20 by recovery"] = fc.groupby("recb").apply(summ)
    # 3: two-day slide without sharp fall, falling calm
    sl = A[(A.reg == "falling calm") & (A.fall2ago > -1) & (A.rec < -1)].drop_duplicates(["coin", "w", "cell20"])
    out["falling calm slide no sharp fall x20"] = summ(sl)
    # 4: z1 extremes, all regimes, next 5 days
    A["z1b"] = pd.cut(A["z1"], [-np.inf, -2, -1, 1, 2, np.inf])
    g5 = A[A.pos % 5 == 0]
    out["x5 by z1 bucket x regime-trend"] = g5.groupby(["trend", "z1b"]).apply(lambda g: summ(g, "x5")).unstack()["t"] if False else g5.groupby(["trend", "z1b"]).apply(lambda g: summ(g, "x5"))
    # 5: 20-day past stretch quintile in falling calm -> x20
    fcg = g20[g20.reg == "falling calm"].copy()
    fcg["r20q"] = pd.qcut(fcg["r20b"], 4, duplicates="drop")
    out["falling calm: x20 by past-20d stretch quartile"] = fcg.groupby("r20q").apply(summ)
    # 6: weekday next-day in falling calm
    out["falling calm f1 by weekday"] = A[A.reg == "falling calm"].groupby("wd").apply(lambda g: summ(g, "f1"))
    # 7: book daily
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            dd.append(d.assign(coin=coin, w=w))
    D = pd.concat(dd)
    bw = D.groupby("w")["book_return"].agg(["count", "mean", "std", "sum"])
    out["book by window"] = bw
    # trades
    T = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            T.append(t.assign(coin=coin, w=w))
    T = pd.concat(T) if T else pd.DataFrame()
    if len(T):
        out["trades by coin"] = T.groupby("coin")["net_profit_loss_percent"].agg(["count", "mean", "median"])
        out["trades pnl vs entry forecast corr"] = float(T[["entry_forecast", "net_profit_loss_percent"]].corr().iloc[0, 1])
    out["regime shares"] = A["reg"].value_counts(normalize=True)
    return out
