def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; r = c.pct_change()
            sd = r.rolling(20).std()
            b["width"] = (b["high"] - b["low"]) / c / sd
            b["ret1"] = r
            b["up20"] = c / c.shift(20) - 1
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            b["clv"] = (c - b["low"]) / rng
            for h in (1, 3, 5, 10, 20):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["ra"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            rows.append(b[["coin", "win", "year", "pos", "width", "ret1", "up20", "clv", "f1", "f3", "f5", "f10", "f20", "ra", "forecast", "timestamp"]])
    d = pd.concat(rows, ignore_index=True)
    out = {}
    # drift per coin per horizon from non-overlapping grid, all windows
    drift = {}
    for h in (1, 3, 5, 10, 20):
        g = d[d["pos"] % h == 0]
        drift[h] = g.groupby("coin")[f"f{h}"].mean()
    def ex(sub, h):
        s = sub[sub["pos"] % h == 0].dropna(subset=[f"f{h}", "width"])
        return s[f"f{h}"] - s["coin"].map(drift[h]), s
    ra = d[d["ra"]].copy()
    ra["wq"] = ra.groupby("coin")["width"].transform(lambda x: pd.qcut(x.rank(method="first"), 5, labels=False))
    tab = []
    for h in (1, 3, 5, 10, 20):
        e, s = ex(ra, h)
        sl = stats.linregress(s["width"], e)
        row = {"h": h, "n": len(e), "mean_ex": e.mean(), "t_mean": e.mean() / (e.std() / np.sqrt(len(e))), "slope": sl.slope, "t_slope": sl.slope / sl.stderr, "spearman": stats.spearmanr(s["width"], e)[0]}
        for q in range(5):
            row[f"q{q}"] = e[s["wq"] == q].mean()
        tab.append(row)
    out["rising_agitated_by_horizon_width_quintiles"] = pd.DataFrame(tab)
    # same in all bars (any regime) h=5
    tab = []
    for name, sub in [("all", d), ("ra", ra), ("ra_up20pos", ra[ra["up20"] > 0]), ("ra_up20neg", ra[ra["up20"] <= 0]), ("ra_upclose", ra[ra["ret1"] > 0]), ("ra_downclose", ra[ra["ret1"] <= 0]), ("ra_clv_hi", ra[ra["clv"] > 0.5]), ("ra_clv_lo", ra[ra["clv"] <= 0.5])]:
        for h in (5, 10):
            e, s = ex(sub, h)
            sl = stats.linregress(s["width"], e)
            tab.append({"set": name, "h": h, "n": len(e), "mean_ex": e.mean(), "t_mean": e.mean() / (e.std() / np.sqrt(len(e))), "slope": sl.slope, "t_slope": sl.slope / sl.stderr})
    out["subsets"] = pd.DataFrame(tab)
    # by coin and by year, h=5
    e, s = ex(ra, 5)
    s = s.assign(e=e)
    def agg(g):
        sl = stats.linregress(g["width"], g["e"]) if len(g) > 5 else None
        return pd.Series({"n": len(g), "mean_ex": g["e"].mean(), "slope": sl.slope if sl else np.nan, "t_slope": (sl.slope / sl.stderr) if sl else np.nan, "wide_minus_narrow": g.loc[g["wq"] >= 3, "e"].mean() - g.loc[g["wq"] <= 1, "e"].mean()})
    out["by_coin_h5"] = s.groupby("coin").apply(agg)
    out["by_year_h5"] = s.groupby("year").apply(agg)
    # interactions: width quintile x close direction, h5
    s["dir"] = np.where(s["ret1"] > 0, "up", "down")
    out["wq_x_dir_h5"] = s.pivot_table(index="wq", columns="dir", values="e", aggfunc=["mean", "count"])
    # width quintile x clv
    s["clvh"] = np.where(s["clv"] > 0.5, "hi", "lo")
    out["wq_x_clv_h5"] = s.pivot_table(index="wq", columns="clvh", values="e", aggfunc=["mean", "count"])
    # wide down day with low close (capitulation) vs others: ret1 sign x clv
    out["ret1_quint_h5"] = s.groupby(pd.qcut(s["ret1"], 5, labels=False))["e"].agg(["mean", "count"])
    return out
