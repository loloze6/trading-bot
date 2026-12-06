def explore(data):
    import numpy as np, pandas as pd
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
                "rng": ((h - l) / c) / ((h - l) / c).rolling(20, min_periods=10).mean(),
                "volr": v / v.rolling(20, min_periods=10).mean(),
                "uw": (h - np.maximum(o, c)) / (h - l).where(h > l),
                "lw": (np.minimum(o, c) - l) / (h - l).where(h > l),
                "inreg": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                "pos": b["postRebalance_current_allocation"],
                "pnl": b["postRebalance_current_allocation"] * (c.shift(-1) / c - 1),
            })
            for H in (1, 2, 3):
                f[f"ret{H}"] = c.shift(-H) / c - 1
            f["i"] = np.arange(len(b))
            rows.append(f)
    df = pd.concat(rows, ignore_index=True)
    out = {}
    def tday(s, col):
        d = s.groupby("ts")[col].sum()
        return d.mean() / (d.std(ddof=1) / np.sqrt(len(d))) if len(d) > 2 else np.nan
    def grid(H, off=0):
        g = df[(df["i"] - off) % H == 0].dropna(subset=[f"ret{H}"]).copy()
        drift = g.groupby("coin")[f"ret{H}"].mean()
        g["ex"] = g[f"ret{H}"] - g["coin"].map(drift)
        return g[g["inreg"]]
    # clv quintiles, horizons and grid offsets
    rr = []
    for H in (1, 2, 3):
        for off in range(H):
            g = grid(H, off).dropna(subset=["clv"])
            g["q"] = pd.qcut(g["clv"].rank(method="first"), 5, labels=False)
            top = g[g["q"] == 4]; bot = g[g["q"] == 0]
            # slope t of ex on clv, day-clustered approx via day sums of x*e
            x = g["clv"] - g["clv"].mean()
            beta = (x * g["ex"]).sum() / (x ** 2).sum()
            e = g["ex"] - g["ex"].mean() - beta * x
            sc = (x * e).groupby(g["ts"]).sum()
            se = np.sqrt((sc ** 2).sum()) / (x ** 2).sum()
            rr.append({"H": H, "off": off, "n": len(g), "top_mean_%": top["ex"].mean() * 100,
                       "top_t": tday(top, "ex"), "bot_mean_%": bot["ex"].mean() * 100,
                       "bot_t": tday(bot, "ex"), "slope_t": beta / se})
    out["clv by H and grid offset"] = pd.DataFrame(rr)
    g = grid(2).dropna(subset=["clv", "rng", "volr"])
    g["cq"] = pd.qcut(g["clv"].rank(method="first"), 3, labels=["lo", "mid", "hi"])
    g["rq"] = pd.qcut(g["rng"].rank(method="first"), 3, labels=["narrow", "mid", "wide"])
    g["vq"] = pd.qcut(g["volr"].rank(method="first"), 3, labels=["lowv", "midv", "highv"])
    def cell(s):
        return pd.Series({"n": len(s), "mean_%": s["ex"].mean() * 100, "t": tday(s, "ex")})
    out["H2 clv x range"] = g.groupby(["cq", "rq"], observed=True).apply(cell)
    out["H2 clv x volume"] = g.groupby(["cq", "vq"], observed=True).apply(cell)
    g2 = g.dropna(subset=["uw"])
    g2["uq"] = pd.qcut(g2["uw"].rank(method="first"), 5, labels=False)
    out["H2 upper wick quintile"] = g2.groupby("uq").apply(cell)
    # by window-group: clv top tercile mean per year
    g["year"] = pd.to_datetime(g["ts"]).dt.year
    out["H2 hi clv by year"] = g[g["cq"] == "hi"].groupby("year").apply(cell)
    out["H2 hi clv by coin"] = g[g["cq"] == "hi"].groupby("coin").apply(cell)
    # book: pnl by clv at the bar the position was set
    b = df[df["inreg"]].dropna(subset=["pnl", "clv"]).copy()
    b["cq"] = pd.qcut(b["clv"].rank(method="first"), 5, labels=False)
    out["book bar pnl by clv quintile (bps)"] = b.groupby("cq").agg(n=("pnl", "size"), pnl_bps=("pnl", lambda s: s.mean() * 1e4), pos=("pos", "mean"))
    return out
