def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            tc = b["trade_count"].astype(float)
            vol = b["volume"].astype(float)
            ats = vol / tc.replace(0, np.nan)
            b["r1"] = c.pct_change()
            b["r3"] = c / c.shift(3) - 1
            b["tcx"] = tc / tc.shift(1).rolling(30, min_periods=20).mean() - 1
            b["atsx"] = ats.rolling(3).mean() / ats.rolling(30, min_periods=20).mean() - 1
            b["sd20"] = b["r1"].rolling(20, min_periods=15).std()
            for h in (1, 3, 5, 10):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["dayk"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b)
    A = pd.concat(rows, ignore_index=True)
    out = {}
    def tday(df, col):
        x = df[[col, "dayk"]].dropna()
        if len(x) < 3: return pd.Series({"n": len(x), "days": 0, "mean": np.nan, "median": np.nan, "t": np.nan})
        s = x.groupby("dayk")[col].sum(); D = len(s)
        m = x[col].mean()
        dev = (x[col] - m).groupby(x["dayk"]).sum()
        se = np.sqrt((dev ** 2).sum() * D / max(D - 1, 1)) / len(x)
        return pd.Series({"n": len(x), "days": D, "mean": m, "median": x[col].median(), "t": m / se if se > 0 else np.nan})
    # drift per coin per horizon on own grid
    for h in (1, 3, 5, 10):
        g = A[A["pos"] % h == 0]
        dr = g.groupby("coin")[f"f{h}"].mean()
        A[f"e{h}"] = A[f"f{h}"] - A["coin"].map(dr)
    G = A[A["pos"] % 10 == 0].dropna(subset=["tcx", "atsx", "r3", "e10"]).copy()
    # (a) quiet small-trade rise: r3>0, tc not above norm, ats below norm
    Q = G[(G.r3 > 0) & (G.tcx <= 0) & (G.atsx < 0)]
    out["a quiet small-trade rise by trend"] = Q.groupby("regime_trend").apply(lambda d: tday(d, "e10"))
    out["a by agitation"] = Q.groupby("regime_agitation").apply(lambda d: tday(d, "e10"))
    out["a by year"] = Q.groupby("year").apply(lambda d: tday(d, "e10"))
    Q2 = Q.copy(); Q2["ab"] = pd.qcut(Q2["atsx"], 3, labels=False)
    out["a by atsx tercile (0 most shortfall)"] = Q2.groupby("ab").apply(lambda d: tday(d, "e10"))
    # all r3>0 & tc<=0: grade by atsx
    R = G[(G.r3 > 0) & (G.tcx <= 0)].copy(); R["ab"] = pd.qcut(R["atsx"], 4, labels=False)
    out["r3>0 tc<=norm by atsx quartile"] = R.groupby("ab").apply(lambda d: tday(d, "e10"))
    # crowd-up rising: median and by year
    C = G[(G.r3 > 0) & (G.tcx > 0) & (G.atsx < 0) & (G.regime_trend == "rising")]
    out["crowd-up rising by year"] = C.groupby("year").apply(lambda d: tday(d, "e10"))
    # (b) sharp daily fall z<=-2: forward horizons, by trend x agitation, on own h grid
    A["z"] = A["r1"] / A["sd20"]
    res = {}
    for h in (1, 3, 5):
        g = A[(A["pos"] % h == 0) & (A["z"] <= -2)]
        res[h] = g.groupby(["regime_trend", "regime_agitation"]).apply(lambda d: tday(d, f"e{h}"))
    out["fall z<=-2 next1d"] = res[1]
    out["fall z<=-2 next3d"] = res[3]
    out["fall z<=-2 next5d"] = res[5]
    # graded: z bins in agitated, 3d
    g = A[(A["pos"] % 3 == 0) & (A.regime_agitation == "agitated")].dropna(subset=["z"]).copy()
    g["zb"] = pd.cut(g["z"], [-99, -2.5, -1.5, -0.5, 0.5, 1.5, 2.5, 99])
    out["agitated z bins next3d"] = g.groupby("zb").apply(lambda d: tday(d, "e3"))
    # weekday of coin returns by year (Sat)
    Dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; Dd.append(d)
    Dd = pd.concat(Dd, ignore_index=True)
    Dd["dow"] = pd.to_datetime(Dd["day"]).dt.dayofweek
    Dd["year"] = pd.to_datetime(Dd["day"]).dt.year
    out["saturday coin return by year"] = Dd[Dd.dow == 5].groupby("year")["coin_return"].agg(["count", "mean"])
    # book's largest days: what preceded
    Dd = Dd.sort_values(["coin", "day"])
    top = Dd.dropna(subset=["book_return"])
    q = top["book_return"].quantile([0.01, 0.99])
    out["book extreme days count"] = pd.Series({"low1pct": (top.book_return <= q.iloc[0]).sum(), "hi1pct": (top.book_return >= q.iloc[1]).sum(), "q01": q.iloc[0], "q99": q.iloc[1]})
    return out
