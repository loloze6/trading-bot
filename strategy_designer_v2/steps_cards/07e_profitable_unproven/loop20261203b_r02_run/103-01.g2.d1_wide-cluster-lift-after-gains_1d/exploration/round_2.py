def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    allrows = []
    for coin, wins in bars.items():
        cr = [b["close"].pct_change().dropna() for b in wins.values()]
        mu = pd.concat(cr).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            b["inreg"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            b["ret20"] = b["close"] / b["close"].shift(20) - 1
            rng = (b["high"] - b["low"])
            b["ratio3"] = rng.rolling(3).mean() / rng.rolling(20).mean() - 1
            b["ratio1"] = rng / rng.rolling(20).mean() - 1
            b["up"] = b["close"] > b["open"]
            for h in (1, 2, 3, 5, 10):
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["coin"] = coin; b["win"] = w; b["mu"] = mu
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["idx"] = np.arange(len(b))
            b["pos"] = b["postRebalance_current_allocation"]
            b["bnext"] = b["postRebalance_total_value"].shift(-1) / b["postRebalance_total_value"] - 1
            allrows.append(b)
    A = pd.concat(allrows, ignore_index=True)
    G = A[A["inreg"]]
    res = []
    for h in (1, 2, 3, 5, 10):
        g = G[(G["idx"] % h) == 0].dropna(subset=[f"f{h}", "ratio1", "ratio3"])
        ex = g[f"f{h}"] - g["mu"] * h
        for var in ("ratio1", "ratio3"):
            for name, m in [("all", np.ones(len(g), bool)), ("noXRP", (g["coin"] != "XRPUSD").values),
                            ("up", g["up"].values), ("down", (~g["up"]).values), ("no2020", (g["year"] != 2020).values)]:
                gg = g[m]; e = ex[m]
                if len(gg) < 10: continue
                sl = stats.linregress(gg[var], e)
                res.append({"h": h, "var": var, "set": name, "n": len(gg), "slope_t": sl.slope / sl.stderr})
    out["slopes"] = pd.DataFrame(res)
    # tercile of single-day range, h=1 and 3, excess
    res = []
    for h in (1, 3, 5):
        g = G[(G["idx"] % h) == 0].dropna(subset=[f"f{h}", "ratio1"])
        ex = g[f"f{h}"] - g["mu"] * h
        q = pd.qcut(g["ratio1"], 3, labels=False)
        for k in range(3):
            e = ex[q == k]
            res.append({"h": h, "tercile": k, "n": len(e), "ratio1": g["ratio1"][q == k].mean(),
                        "ex_pct": e.mean() * 100, "t": stats.ttest_1samp(e, 0).statistic})
    out["day_range_terciles"] = pd.DataFrame(res)
    # per-year slope h=1 ratio1
    res = []
    g = G.dropna(subset=["f1", "ratio1"])
    ex = g["f1"] - g["mu"]
    for y, gg in g.groupby("year"):
        if len(gg) < 15: continue
        sl = stats.linregress(gg["ratio1"], ex.loc[gg.index])
        res.append({"year": y, "n": len(gg), "slope_t": sl.slope / sl.stderr})
    for c, gg in g.groupby("coin"):
        sl = stats.linregress(gg["ratio1"], ex.loc[gg.index])
        res.append({"year": c, "n": len(gg), "slope_t": sl.slope / sl.stderr})
    out["h1_ratio1_by_year_coin"] = pd.DataFrame(res)
    # book without XRP / without 2020
    R = A[A["inreg"]].dropna(subset=["bnext"])
    for name, m in [("noXRP", R["coin"] != "XRPUSD"), ("no2020", R["year"] != 2020)]:
        D = R[m].groupby(["win", "timestamp"])["bnext"].mean()
        out[f"book_{name}"] = pd.Series({"days": len(D), "mean_bps": D.mean() * 1e4,
                                         "sharpe": D.mean() / D.std() * np.sqrt(365)})
    return out
