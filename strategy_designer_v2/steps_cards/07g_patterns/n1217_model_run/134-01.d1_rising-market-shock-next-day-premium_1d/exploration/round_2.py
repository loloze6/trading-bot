def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            s = r.rolling(20).std(ddof=1)
            d = pd.DataFrame({
                "coin": coin, "win": w,
                "ts": pd.to_datetime(b["timestamp"]),
                "r": r, "z": r / s,
                "n1": c.shift(-1) / c - 1,
                "n2": c.shift(-2) / c - 1,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "pos": b["postRebalance_current_allocation"].astype(float),
                "pi": np.arange(len(b)),
            })
            rows.append(d)
    df = pd.concat(rows, ignore_index=True)
    df["day"] = df["ts"].dt.normalize()
    mu = df.groupby("coin")["n1"].mean()
    df["x1"] = df["n1"] - df["coin"].map(mu)
    mu2 = df[df.pi % 2 == 0].groupby("coin")["n2"].mean()
    df["x2"] = df["n2"] - df["coin"].map(mu2)
    df = df.dropna(subset=["z", "x1"])

    def summ(g, col="x1"):
        g = g.dropna(subset=[col])
        ps = g.groupby("day")[col].sum()
        n = len(ps)
        t = ps.mean() / (ps.std(ddof=1) / np.sqrt(n)) if n > 2 else np.nan
        return pd.Series({"mean%": 100 * g[col].mean(), "cases": len(g), "days": n, "t_day": t})

    def slope(g, xcol, col="x1"):
        g = g.dropna(subset=[col, xcol])
        if len(g) < 20:
            return pd.Series({"slope_bps": np.nan, "t": np.nan, "n": len(g)})
        sl = stats.linregress(g[xcol], g[col])
        return pd.Series({"slope_bps": sl.slope * 1e4, "t": sl.slope / sl.stderr, "n": len(g)})

    out = {}
    up = df[df.z >= 1].copy()
    dn = df[df.z <= -1].copy()
    out["up_shock_slope_by_trend"] = up.groupby("trend").apply(lambda g: slope(g, "z"))
    out["up_shock_slope_by_agit"] = up.groupby("agit").apply(lambda g: slope(g, "z"))
    out["dn_shock_slope_by_trend"] = dn.assign(az=dn.z.abs()).groupby("trend").apply(lambda g: slope(g, "az"))
    out["up_shock_by_trend_agit"] = up.groupby(["trend", "agit"]).apply(summ)
    out["dn_shock_by_trend_agit"] = dn.groupby(["trend", "agit"]).apply(summ)
    # per-window sign consistency, up shocks z>=1 all regimes
    pw = up.groupby("win")["x1"].mean()
    out["up_shock_windows_pos_share"] = pd.Series({"pos": (pw > 0).sum(), "n": len(pw)})
    pwr = up[up.trend == "rising"].groupby("win")["x1"].mean()
    out["up_shock_rising_windows_pos"] = pd.Series({"pos": (pwr > 0).sum(), "n": len(pwr)})
    out["up_shock_slope_by_year"] = up.groupby(up.ts.dt.year).apply(lambda g: slope(g, "z"))
    # two-day horizon, up shocks, grid
    g2 = df[df.pi % 2 == 0]
    g2 = g2.assign(zb=pd.cut(g2.z, [-np.inf, -2, -1, 0, 1, 2, np.inf]))
    out["x2_zbin_all"] = g2.groupby("zb", observed=True).apply(lambda g: summ(g, "x2"))
    # book: largest gains and losses days, signed z of previous day
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            dd.append(d.assign(coin=coin, win=w))
    days = pd.concat(dd, ignore_index=True).dropna(subset=["book_return"])
    br = days.groupby("day")["book_return"].mean()
    q = br.quantile([0.02, 0.98])
    out["book_tail_counts"] = pd.Series({"q02%": 100 * q.iloc[0], "q98%": 100 * q.iloc[1], "days": len(br)})
    # held position: mean x1 split by previous shock sign where in position
    inpos = df[df.pos > 0]
    out["in_position_by_shock_sign"] = inpos.assign(sg=np.sign(inpos.z)).groupby("sg").apply(summ)
    return out
