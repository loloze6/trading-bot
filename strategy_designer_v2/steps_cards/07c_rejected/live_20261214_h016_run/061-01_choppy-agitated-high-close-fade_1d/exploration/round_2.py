def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values.astype(float); h = b["high"].values.astype(float); l = b["low"].values.astype(float)
            n = len(b)
            rng = h - l
            cl = np.where(rng > 0, (c - l) / np.where(rng > 0, rng, 1), np.nan)
            prevc = np.r_[np.nan, c[:-1]]
            r1 = c / prevc - 1
            lr = pd.Series(np.log(c)).diff()
            vol20 = lr.rolling(20).std().values
            f1 = np.full(n, np.nan); f1[:-1] = c[1:] / c[:-1] - 1
            f2b = np.full(n, np.nan); f2b[:-2] = c[2:] / c[1:-1] - 1  # day 2 alone
            f2 = np.full(n, np.nan); f2[:-2] = c[2:] / c[:-2] - 1
            df = pd.DataFrame({"coin": coin, "w": w, "i": np.arange(n), "cl": cl, "r1": r1, "rv": (rng / c) / vol20,
                               "f1": f1, "f2b": f2b, "f2": f2, "ts": pd.to_datetime(b["timestamp"]).values,
                               "reg": b["regime_trend"].astype(str).values + " " + b["regime_agitation"].astype(str).values})
            rows.append(df)
    df = pd.concat(rows, ignore_index=True)
    df["day"] = df["ts"].dt.floor("D")
    # drift per coin over all windows (non-overlap grid H=1 = all bars)
    d1 = df.groupby("coin")["f1"].mean()
    d2 = df[df.i % 2 == 0].groupby("coin")["f2"].mean()
    df["ex1"] = df["f1"] - df["coin"].map(d1)
    df["ex2"] = df["f2"] - df["coin"].map(d2)
    df["ex2b"] = df["f2b"] - df["coin"].map(d1)
    def clus(x, ycol, xcol="cl"):
        x = x.dropna(subset=[ycol, xcol])
        if len(x) < 25: return pd.Series({"n": len(x), "days": np.nan, "slope%": np.nan, "t_cl": np.nan})
        X = x[xcol].values; Y = x[ycol].values
        Xc = X - X.mean()
        b1 = (Xc * (Y - Y.mean())).sum() / (Xc ** 2).sum()
        e = (Y - Y.mean()) - b1 * Xc
        s = pd.Series(Xc * e).groupby(x["day"].values).sum()
        se = np.sqrt((s ** 2).sum()) / (Xc ** 2).sum()
        return pd.Series({"n": len(x), "days": x["day"].nunique(), "slope%": 100 * b1, "t_cl": b1 / se})
    out = {}
    ca = df[df.reg == "choppy agitated"].copy()
    out["CA clustered slope on cl: 1d, day2 alone, 2d(grid)"] = pd.DataFrame({
        "1d": clus(ca, "ex1"), "day2 only": clus(ca, "ex2b"), "2d grid": clus(ca[ca.i % 2 == 0], "ex2")}).T.round(3)
    out["1d clustered slope on cl, by regime"] = df.groupby("reg").apply(lambda x: clus(x, "ex1")).round(3)
    ca["q"] = pd.qcut(ca["cl"], 5, labels=False)
    def mt(x, col):
        x = x.dropna(subset=[col]); s = x.groupby("day")[col].apply(lambda v: (v - x[col].mean()).sum())
        se = np.sqrt((s ** 2).sum()) / len(x)
        return pd.Series({"n": len(x), "mean%": 100 * x[col].mean(), "t_cl": x[col].mean() / se})
    out["CA 1d excess by cl quintile"] = ca.groupby("q").apply(lambda x: mt(x, "ex1")).round(3)
    out["CA day2-only excess by cl quintile"] = ca.groupby("q").apply(lambda x: mt(x, "ex2b")).round(3)
    out["CA 1d slope by coin"] = ca.groupby("coin").apply(lambda x: clus(x, "ex1")).round(3)
    out["CA 1d slope by year"] = ca.groupby(ca.ts.dt.year).apply(lambda x: clus(x, "ex1")).round(3)
    ca["rq"] = pd.qcut(ca["rv"], 3, labels=False)
    out["CA 1d slope by range/vol tercile"] = ca.groupby("rq").apply(lambda x: clus(x, "ex1")).round(3)
    ca["up"] = np.sign(ca["r1"])
    out["CA 1d slope by day sign"] = ca.groupby("up").apply(lambda x: clus(x, "ex1")).round(3)
    ca["ws"] = ca["w"].str[1:].astype(int)
    ca["half"] = np.where(ca["ws"] <= 9, "w1-w9", "w10-w18")
    out["CA 1d slope by window half"] = ca.groupby("half").apply(lambda x: clus(x, "ex1")).round(3)
    ca["clrv"] = ca["cl"] * ca["rv"]
    out["CA 1d slope on cl x range/vol"] = clus(ca, "ex1", "clrv").round(3).to_frame("v")
    return out
