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
            uw = h - np.maximum(o, c)
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "wick": uw / mr, "wshare": uw / rng.replace(0, np.nan),
                               "red": (c < o), "ret1d": c / c.shift(1) - 1,
                               "ret5": c / c.shift(5) - 1,
                               "near10": h >= h.shift(1).rolling(10, min_periods=10).max(),
                               "cc": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm"),
                               "yr": pd.to_datetime(b["timestamp"]).dt.year})
            for hz in (1, 3, 5, 10):
                df["f%d" % hz] = c.shift(-hz) / c - 1
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    out = {}
    res, grad = [], []
    for hz in (1, 3, 5, 10):
        g = d[d["pos"] % hz == 0].copy()
        drift = g.groupby("coin")["f%d" % hz].mean()
        g["ex"] = -(g["f%d" % hz] - g["coin"].map(drift))  # short direction
        g = g[g["cc"]].dropna(subset=["ex", "wick"])
        med = g["wick"].median()
        for name, m in [("wick>med", g["wick"] > med), ("wick<=med", g["wick"] <= med),
                        ("red&wick>med", g["red"] & (g["wick"] > med)),
                        ("green&wick>med", ~g["red"] & (g["wick"] > med)),
                        ("near10&wick>med", g["near10"] & (g["wick"] > med)),
                        ("wshare>0.5", g["wshare"] > 0.5), ("ret5>0", g["ret5"] > 0), ("ret5<=0", g["ret5"] <= 0)]:
            x = g.loc[m, "ex"]
            res.append({"h": hz, "grp": name, "n": len(x), "short_ex%": x.mean() * 100,
                        "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan})
        for var in ("wick", "wshare"):
            r = stats.spearmanr(g[var], g["ex"])
            grad.append({"h": hz, "var": var, "n": len(g), "rho": r.statistic, "p": r.pvalue})
        if hz == 3:
            out["h3_short_ex_by_coin"] = g.groupby("coin")["ex"].agg(["size", "mean"])
            out["h3_short_ex_by_year"] = g.groupby("yr")["ex"].agg(["size", "mean"])
            out["h3_short_ex_by_win"] = g.groupby("win")["ex"].agg(["size", "mean"])
            gr = g[g["ret5"] > 0].copy()
            r = stats.spearmanr(gr["wick"], gr["ex"])
            out["h3_after_5d_rise_wick_rho"] = "n=%d rho=%.3f p=%.3f" % (len(gr), r.statistic, r.pvalue)
        if hz == 10:
            gr = g.copy()
            gr["wq"] = pd.qcut(gr["wick"], 3, labels=False, duplicates="drop")
            out["h10_by_wick_tercile"] = gr.groupby("wq")["ex"].agg(["size", "mean"])
            gr["rq"] = pd.qcut(gr["ret5"], 3, labels=False, duplicates="drop")
            out["h10_by_ret5_tercile"] = gr.groupby("rq").agg(n=("ex", "size"), r5=("ret5", "mean"), ex=("ex", "mean"))
    out["groups_short_dir"] = pd.DataFrame(res)
    out["grading_spearman"] = pd.DataFrame(grad)
    return out
