def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(20).std()
            b["rng"] = ((b["high"] - b["low"]) / c) / sd
            b["ret20"] = c / c.shift(20) - 1
            b["upday"] = (c > b["open"]).astype(int)
            b["clpos"] = (c - b["low"]) / (b["high"] - b["low"])
            for h in (1, 3, 5, 10):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["coin"] = coin; b["win"] = w
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["pos"] = np.arange(len(b))
            rows.append(b)
    d = pd.concat(rows, ignore_index=True)
    # coin mean per horizon on non-overlapping grid, all windows
    out = {}
    res = []
    for h in (1, 3, 5, 10):
        g = d[d["pos"] % h == 0]
        mu = g.groupby("coin")[f"f{h}"].mean()
        gg = g[(g.regime_trend == "rising") & (g.regime_agitation == "agitated")].copy()
        gg["ex"] = gg[f"f{h}"] - gg["coin"].map(mu)
        for xname in ("forecast", "rng", "ret20"):
            s = gg[[xname, "ex"]].dropna()
            if len(s) > 10:
                lr = stats.linregress(s[xname], s["ex"])
                res.append({"h": h, "x": xname, "n": len(s), "slope": lr.slope, "t": lr.slope / lr.stderr})
        if h == 3:
            g3 = gg
    out["slopes_by_h_x"] = pd.DataFrame(res)
    g3 = g3.dropna(subset=["ex"])
    g3["fpos"] = g3["forecast"] > 0
    out["by_fpos"] = g3.groupby("fpos")["ex"].agg(["count", "mean", "std"])
    g3["rq"] = pd.qcut(g3["rng"], 4, labels=False, duplicates="drop")
    out["by_rng_q"] = g3.groupby("rq")["ex"].agg(["count", "mean", "std"])
    g3["tq"] = pd.qcut(g3["ret20"], 4, labels=False, duplicates="drop")
    out["by_ret20_q"] = g3.groupby("tq")["ex"].agg(["count", "mean", "std"])
    out["by_coin_fpos"] = g3.groupby(["coin", "fpos"])["ex"].agg(["count", "mean"])
    out["by_year_fpos"] = g3.groupby(["year", "fpos"])["ex"].agg(["count", "mean"])
    out["by_upday_rngq"] = g3.groupby(["upday", "rq"])["ex"].agg(["count", "mean"])
    fp = g3[g3.fpos]
    out["fpos_forecast_q"] = fp.groupby(pd.qcut(fp["forecast"], 4, labels=False, duplicates="drop"))["ex"].agg(["count", "mean"])
    return out
