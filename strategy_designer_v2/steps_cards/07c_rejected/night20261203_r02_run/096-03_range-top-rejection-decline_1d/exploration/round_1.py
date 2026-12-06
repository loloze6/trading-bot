def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            o, h, l, c = b["open"], b["high"], b["low"], b["close"]
            rng = (h - l)
            mr = rng.shift(1).rolling(30, min_periods=30).mean()
            ph = h.shift(1).rolling(30, min_periods=30).max()
            wick = (h - np.maximum(o, c)) / mr
            push = (h >= ph) & (c < ph)
            cc = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            for hz in (1, 3, 5, 10):
                fr = c.shift(-hz) / c - 1
                b["f%d" % hz] = fr
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)), "wick": wick,
                               "push": push, "cc": cc, "ret1d": c / c.shift(1) - 1,
                               "close_loc": (c - l) / rng.replace(0, np.nan),
                               "yr": pd.to_datetime(b["timestamp"]).dt.year,
                               "f1": b["f1"], "f3": b["f3"], "f5": b["f5"], "f10": b["f10"]})
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    out = {}
    # drift per coin per horizon on grid
    res = []
    for hz in (1, 3, 5, 10):
        g = d[d["pos"] % hz == 0].copy()
        drift = g.groupby("coin")["f%d" % hz].mean()
        g["ex"] = g["f%d" % hz] - g["coin"].map(drift)
        for name, m in [("push_cc", g["push"] & g["cc"]), ("other_cc", ~g["push"] & g["cc"]),
                        ("push_all", g["push"]), ("cc_all", g["cc"])]:
            x = g.loc[m, "ex"].dropna()
            res.append({"h": hz, "grp": name, "n": len(x), "mean%": x.mean() * 100,
                        "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan})
    out["excess_by_horizon_group (long dir)"] = pd.DataFrame(res)
    # grading: wick tercile among cc days on grid 3
    g = d[(d["pos"] % 3 == 0) & d["cc"]].copy()
    drift = d[d["pos"] % 3 == 0].groupby("coin")["f3"].mean()
    g["ex"] = g["f3"] - g["coin"].map(drift)
    g = g.dropna(subset=["wick", "ex"])
    g["wq"] = pd.qcut(g["wick"], 4, labels=False, duplicates="drop")
    out["cc_grid3_by_wick_quartile"] = g.groupby("wq").agg(n=("ex", "size"), wick=("wick", "mean"), ex_pct=("ex", lambda s: s.mean() * 100))
    out["cc_grid3_corr_wick_ex"] = str(stats.spearmanr(g["wick"], g["ex"]))
    gp = g[g["push"]]
    out["push_cc_grid3_corr_wick_ex"] = str((len(gp), stats.spearmanr(gp["wick"], gp["ex"])))
    out["push_cc_by_coin"] = gp.groupby("coin")["ex"].agg(["size", "mean"])
    out["push_cc_by_year"] = gp.groupby("yr")["ex"].agg(["size", "mean"])
    g["cl"] = pd.qcut(g["close_loc"], 4, labels=False, duplicates="drop")
    out["cc_grid3_by_closeloc_quartile"] = g.groupby("cl").agg(n=("ex", "size"), ex_pct=("ex", lambda s: s.mean() * 100))
    g["r1q"] = pd.qcut(g["ret1d"], 4, labels=False, duplicates="drop")
    out["cc_grid3_by_ret1d_quartile"] = g.groupby("r1q").agg(n=("ex", "size"), r=("ret1d", "mean"), ex_pct=("ex", lambda s: s.mean() * 100))
    return out
