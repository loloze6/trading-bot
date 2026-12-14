import numpy as np, pandas as pd

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].astype(float)
            allr.append(c.pct_change().dropna())
        mu = pd.concat(allr).mean() if allr else 0.0
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            h, l, c, o = [b[k].astype(float) for k in ("high", "low", "close", "open")]
            rng = (h - l).replace(0, np.nan)
            cl = 2 * (c - l) / rng - 1
            d = pd.DataFrame({
                "coin": coin, "win": w,
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "cl": cl,
                "dayret": c / c.shift(1) - 1,
                "range": rng / c,
                "pos": b["postRebalance_current_allocation"].astype(float),
                "reg": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated"),
                "pos_in_win": np.arange(len(b)),
            })
            for hh in (1, 2, 3, 5):
                d[f"x{hh}"] = (c.shift(-hh) / c - 1) - mu * hh
            rows.append(d)
    df = pd.concat(rows, ignore_index=True)
    r = df[df.reg & df.cl.notna() & df.x1.notna()].copy()

    def slope(g, y="x1", x="cl"):
        g = g[[x, y, "day"]].dropna()
        if len(g) < 20:
            return pd.Series({"n": len(g), "slope": np.nan, "t": np.nan})
        xx = g[x] - g[x].mean()
        yy = g[y] - g[y].mean()
        b_ = (xx * yy).sum() / (xx ** 2).sum()
        e = yy - b_ * xx
        sc = (xx * e).groupby(g["day"]).sum()
        G = len(sc)
        var = (sc ** 2).sum() / (xx ** 2).sum() ** 2 * G / (G - 1)
        return pd.Series({"n": len(g), "days": G, "slope": b_, "t": b_ / np.sqrt(var)})

    out = {}
    out["all_regime_slope_x1_on_cl (idea: negative)"] = slope(r)
    hz = {}
    for hh in (1, 2, 3, 5):
        g = r[(r.pos_in_win % hh) == 0]
        hz[f"h{hh}"] = slope(g, y=f"x{hh}")
    out["by_horizon_nonoverlap"] = pd.DataFrame(hz).T
    out["by_coin"] = r.groupby("coin").apply(slope)
    out["by_year"] = r.groupby("year").apply(slope)
    r["half"] = np.where(r.cl > 0, "upper(short)", "lower(long)")
    out["by_half"] = r.groupby("half").apply(slope)
    r["q"] = pd.qcut(r.cl, 5, labels=False)
    out["quintile_mean_x1"] = r.groupby("q").agg(n=("x1", "size"), cl=("cl", "mean"), x1=("x1", "mean"),
                                                 t=("x1", lambda s: s.mean() / s.std() * np.sqrt(len(s))))
    r["upday"] = np.where(r.dayret > 0, "up", "down")
    out["by_dayret_sign"] = r.groupby("upday").apply(slope)
    r["rngq"] = pd.qcut(r["range"], 3, labels=["narrow", "mid", "wide"])
    out["by_range_tercile"] = r.groupby("rngq").apply(slope)
    # multivariate: cl beyond dayret
    g = r[["cl", "dayret", "x1"]].dropna()
    X = np.column_stack([np.ones(len(g)), g.cl, g.dayret])
    beta = np.linalg.lstsq(X, g.x1, rcond=None)[0]
    out["beta_cl_dayret_joint"] = pd.Series({"cl": beta[1], "dayret": beta[2], "n": len(g)})
    # calm / other regimes for contrast
    o = df[(~df.reg) & df.cl.notna() & df.x1.notna()].copy()
    o["regname"] = "other"
    out["outside_regime_slope"] = slope(o)
    return out
