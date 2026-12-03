def explore(data):
    import numpy as np, pandas as pd
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]; v = b["volume"]
            r1 = c.pct_change()
            vol20 = r1.rolling(20, min_periods=10).std()
            f = pd.DataFrame({
                "coin": coin, "win": w, "ts": b["timestamp"],
                "clv": ((c - l) / (h - l)).where(h > l, 0.5),
                "r1s": r1 / vol20,
                "r5s": (c / c.shift(5) - 1) / (vol20 * np.sqrt(5)),
                "r20s": (c / c.shift(20) - 1) / (vol20 * np.sqrt(20)),
                "rng": ((h - l) / c) / ((h - l) / c).rolling(20, min_periods=10).mean(),
                "dhigh": c / h.rolling(20, min_periods=10).max() - 1,
                "volr": v / v.rolling(20, min_periods=10).mean(),
                "volreg": vol20 / r1.rolling(90, min_periods=40).std(),
                "body": (c - o) / (h - l).where(h > l),
                "up3": (r1 > 0).astype(int).rolling(3).sum(),
                "inreg": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                "pos": b["postRebalance_current_allocation"],
            })
            for H in (2, 5):
                f[f"ret{H}"] = c.shift(-H) / c - 1
            f["i"] = np.arange(len(b))
            rows.append(f)
    df = pd.concat(rows, ignore_index=True)
    df["wd"] = pd.to_datetime(df["ts"]).dt.weekday
    df["year"] = pd.to_datetime(df["ts"]).dt.year
    res = {}
    for H in (2, 5):
        g = df[df["i"] % H == 0].copy()
        g = g.dropna(subset=[f"ret{H}"])
        drift = g.groupby("coin")[f"ret{H}"].mean()
        g["ex"] = g[f"ret{H}"] - g["coin"].map(drift)
        g = g[g["inreg"]]
        res[H] = g
    out["n cases rising calm H2, H5"] = f"{len(res[2])}, {len(res[5])}"
    def qt(g, col, ex="ex", q=5):
        g = g.dropna(subset=[col, ex]).copy()
        g["q"] = pd.qcut(g[col].rank(method="first"), q, labels=False)
        rr = []
        for k, s in g.groupby("q"):
            d = s.groupby("ts")[ex].sum()
            n = len(s)
            m = s[ex].mean()
            t = d.mean() / (d.std(ddof=1) / np.sqrt(len(d))) if len(d) > 2 else np.nan
            rr.append({"q": k, "mid": s[col].median(), "n": n, "mean_ex_%": m * 100, "t_day": t})
        return pd.DataFrame(rr)
    for H in (2, 5):
        g = res[H]
        for col in ["clv", "r1s", "r5s", "r20s", "rng", "dhigh", "volr", "volreg", "body", "up3"]:
            out[f"H{H} {col}"] = qt(g, col) if col != "up3" else g.groupby("up3")["ex"].agg(["count", "mean"])
    g = res[2]
    out["H2 weekday"] = g.groupby("wd")["ex"].agg(["count", "mean", "std"])
    out["H2 year"] = g.groupby("year")["ex"].agg(["count", "mean"])
    out["H2 coin"] = g.groupby("coin")["ex"].agg(["count", "mean"])
    return out
