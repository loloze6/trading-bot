def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float); o = b["open"].astype(float)
            v = b["volume"].astype(float)
            r1 = c.pct_change()
            sd = r1.rolling(30, min_periods=15).std()
            df = pd.DataFrame({
                "coin": coin, "win": w,
                "ts": pd.to_datetime(b["timestamp"]),
                "r1": r1, "z1": r1 / sd,
                "r3": c / c.shift(3) - 1, "r7": c / c.shift(7) - 1, "r20": c / c.shift(20) - 1,
                "z3": (c / c.shift(3) - 1) / (sd * np.sqrt(3)),
                "z7": (c / c.shift(7) - 1) / (sd * np.sqrt(7)),
                "loc": (h - c) / (h - l).replace(0, np.nan),
                "rng": ((h - l) / c.shift(1)) / sd,
                "volz": v / v.rolling(30, min_periods=15).mean(),
                "fwd1": c.shift(-1) / c - 1,
                "fwd3": c.shift(-3) / c - 1,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "alloc": b["postRebalance_current_allocation"].astype(float),
                "fc": b["forecast"].astype(float),
                "pos": np.arange(len(b)),
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    mu = d.groupby("coin")["fwd1"].mean()
    d["ex1"] = d["fwd1"] - d["coin"].map(mu)
    mu3 = d[d.pos % 3 == 0].groupby("coin")["fwd3"].mean()
    d["ex3"] = d["fwd3"] - d["coin"].map(mu3)
    ca = d[(d.trend == "choppy") & (d.agit == "agitated")].dropna(subset=["ex1"]).copy()
    out = {"n_ca_bars": len(ca), "n_all": len(d.dropna(subset=["ex1"]))}

    def tab(df, col, q=5, y="ex1"):
        x = df.dropna(subset=[col, y]).copy()
        x["b"] = pd.qcut(x[col], q, labels=False, duplicates="drop")
        g = x.groupby("b").agg(lo=(col, "min"), hi=(col, "max"), n=(y, "size"), mean=(y, "mean"), sd=(y, "std"))
        g["t"] = g["mean"] / (g["sd"] / np.sqrt(g["n"]))
        return g.round(4)

    for col in ["z1", "z3", "z7", "r20", "loc", "rng", "volz"]:
        out["CA ex1 by " + col] = tab(ca, col)
    # down days only, location and z1
    dn = ca[ca.r1 < 0]
    out["CA down ex1 by z1"] = tab(dn, "z1", 4)
    out["CA down ex1 by loc"] = tab(dn, "loc", 4)
    # 3-day horizon on non-overlap grid
    g3 = ca[ca.pos % 3 == 0].dropna(subset=["ex3"])
    out["CA ex3 grid by z3"] = tab(g3, "z3", 5, "ex3")
    out["CA ex3 grid by z7"] = tab(g3, "z7", 5, "ex3")
    # weekday
    ca["wd"] = ca.ts.dt.weekday
    g = ca.groupby("wd")["ex1"].agg(["size", "mean", "std"]); g["t"] = g["mean"] / (g["std"] / np.sqrt(g["size"]))
    out["CA ex1 by weekday"] = g.round(4)
    # year
    ca["yr"] = ca.ts.dt.year
    g = ca.groupby("yr")["ex1"].agg(["size", "mean"]); out["CA ex1 by year"] = g.round(4)
    # previous day up vs down and two-day patterns
    ca["prevdn"] = (ca.groupby(["coin", "win"])["r1"].shift(0) < 0)
    # compare with other regimes: z1 bottom quintile by regime
    d2 = d.dropna(subset=["ex1", "z1"]).copy()
    d2["reg"] = d2.trend + " " + d2.agit
    d2["low"] = d2.z1 <= d2.z1.quantile(0.2)
    g = d2[d2.low].groupby("reg")["ex1"].agg(["size", "mean", "std"]); g["t"] = g["mean"] / (g["std"] / np.sqrt(g["size"]))
    out["deep falls (z1 bottom 20%) ex1 by regime"] = g.round(4)
    d2["high"] = d2.z1 >= d2.z1.quantile(0.8)
    g = d2[d2.high].groupby("reg")["ex1"].agg(["size", "mean", "std"]); g["t"] = g["mean"] / (g["std"] / np.sqrt(g["size"]))
    out["big rises (z1 top 20%) ex1 by regime"] = g.round(4)
    # book in CA: position vs ex1
    inpos = ca[ca.alloc > 0]
    out["CA in position ex1 mean, t, n"] = f"{inpos.ex1.mean():.5f}, {stats.ttest_1samp(inpos.ex1, 0).statistic:.2f}, {len(inpos)}"
    out["CA flat ex1 mean, t, n"] = f"{ca[ca.alloc<=0].ex1.mean():.5f}, {stats.ttest_1samp(ca[ca.alloc<=0].ex1, 0).statistic:.2f}, {(ca.alloc<=0).sum()}"
    # by coin
    g = ca.groupby("coin")["ex1"].agg(["size", "mean"]); out["CA ex1 by coin"] = g.round(4)
    return out
