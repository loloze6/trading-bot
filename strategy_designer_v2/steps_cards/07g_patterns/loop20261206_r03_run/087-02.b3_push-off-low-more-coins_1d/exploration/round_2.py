def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd30 = r1.rolling(30, min_periods=20).std()
            low3 = c.shift(1).rolling(3).min()
            hi20 = c.rolling(20, min_periods=10).max()
            hi20p = c.shift(1).rolling(20, min_periods=10).max()
            d = pd.DataFrame({
                "coin": coin, "w": w, "pos": np.arange(len(b)),
                "ts": pd.to_datetime(b["timestamp"]),
                "ra": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated"),
                "push": (c - low3) / low3 / sd30,
                "r1z": r1 / sd30,
                "dhi20z": (c / hi20 - 1) / sd30,
                "brk20z": (c / hi20p - 1) / sd30,
                "f1": c.shift(-1) / c - 1, "f3": c.shift(-3) / c - 1,
                "f5": c.shift(-5) / c - 1, "f10": c.shift(-10) / c - 1,
                "alloc": b["postRebalance_current_allocation"].astype(float),
            })
            rows.append(d)
    df = pd.concat(rows, ignore_index=True)
    df["day"] = df.ts.dt.floor("D")
    def tday(s, days):
        n = len(s)
        if n < 3: return np.nan
        m = s.mean()
        dev = pd.DataFrame({"e": s.values - m, "d": days.values}).groupby("d")["e"].sum()
        se = np.sqrt((dev ** 2).sum()) / n
        return m / se if se > 0 else np.nan
    res = {}
    for H in [1, 3, 5, 10]:
        col = f"f{H}"
        drift = df[df.pos % H == 0].groupby("coin")[col].mean()
        g = df[(df.pos % H == 0) & df.ra & df[col].notna()].copy()
        g["ex"] = g[col] - g.coin.map(drift)
        for var in ["dhi20z", "push", "r1z"]:
            x = g[g[var].notna()].copy()
            x["b"] = pd.qcut(x[var], 5, labels=False, duplicates="drop")
            top = x[x.b == x.b.max()]
            rho, p = stats.spearmanr(x[var], x.ex)
            res[(H, var)] = {"n_top": len(top), "top_mean_ex": round(top.ex.mean(), 4),
                             "top_t": round(tday(top.ex, top.day), 2),
                             "rest_mean_ex": round(x[x.b != x.b.max()].ex.mean(), 4),
                             "rho": round(rho, 3), "p": round(p, 3)}
    out["by horizon, top quintile"] = pd.DataFrame(res).T
    # new-high cases at H=3 by year and coin
    H = 3
    drift = df[df.pos % H == 0].groupby("coin")["f3"].mean()
    g = df[(df.pos % H == 0) & df.ra & df.f3.notna()].copy()
    g["ex"] = g.f3 - g.coin.map(drift)
    nh = g[g.dhi20z >= -1e-12]
    out["new20high by year"] = nh.groupby(nh.ts.dt.year).apply(lambda s: pd.Series({"n": len(s), "mean_ex": s.ex.mean(), "t": tday(s.ex, s.day)})).round(4)
    out["new20high by coin"] = nh.groupby("coin").apply(lambda s: pd.Series({"n": len(s), "mean_ex": s.ex.mean(), "t": tday(s.ex, s.day)})).round(4)
    b = nh[nh.brk20z.notna()].copy()
    b["q"] = pd.qcut(b.brk20z, 3, duplicates="drop")
    out["new20high graded by breakout size"] = b.groupby("q", observed=True).apply(lambda s: pd.Series({"n": len(s), "mean_ex": s.ex.mean(), "t": tday(s.ex, s.day)})).round(4)
    # book: largest daily gains/losses
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            x = d.copy(); x["coin"] = coin; x["w"] = w; dd.append(x)
    dd = pd.concat(dd, ignore_index=True)
    bk = dd.groupby("day")["book_return"].mean().dropna()
    out["book daily: n, mean, share of gain from top 5% days"] = f"{len(bk)}, {bk.mean():.5f}, {bk[bk >= bk.quantile(0.95)].sum() / bk.sum():.2f}, bottom5% sum/total {bk[bk <= bk.quantile(0.05)].sum() / bk.sum():.2f}"
    # trades
    tr = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            x = t.copy(); x["coin"] = coin; tr.append(x)
    tr = pd.concat(tr, ignore_index=True)
    tr["days"] = tr.duration_minutes / 1440
    tr["dq"] = pd.cut(tr.days, [0, 3.5, 6.5, 12, 1e9])
    out["trades by duration"] = tr.groupby("dq", observed=True).agg(n=("net_profit_loss_percent", "size"), mean_net=("net_profit_loss_percent", "mean"), med=("net_profit_loss_percent", "median")).round(3)
    return out
