def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        nonov = {5: [], 10: [], 20: []}
        for w, b in wins.items():
            c = b["close"].values
            for H in nonov:
                for i in range(0, len(c) - H, H):
                    nonov[H].append(c[i + H] / c[i] - 1)
        dr = {H: np.mean(v) if v else np.nan for H, v in nonov.items()}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r1 = c.pct_change()
            sd = r1.rolling(20).std()
            z1 = r1 / sd
            ma200 = c.rolling(200, min_periods=60).mean()
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "z1": z1, "z1lag2": z1.shift(2),
                "slide": (c / c.shift(2) - 1) / (sd.shift(2) * np.sqrt(2)),
                "slide2nofall": (c / c.shift(2) - 1) / (sd * np.sqrt(2)),
                "ret10z": (c / c.shift(10) - 1) / (sd * np.sqrt(10)),
                "dist200": np.log(c / ma200) / (sd * np.sqrt(20)),
                "volratio": sd / r1.rolling(90).std(),
                "trend": b["regime_trend"].values, "agit": b["regime_agitation"].values,
                "alloc": b["postRebalance_current_allocation"].values,
            })
            for H in (5, 10, 20):
                df[f"f{H}"] = (c.shift(-H) / c - 1) - dr[H]
                df[f"cell{H}"] = np.arange(len(b)) // H
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    d["reg"] = d["trend"].astype(str) + " " + d["agit"].astype(str)
    out = {}

    def summ(sub, sign, H=10):
        sub = sub.dropna(subset=[f"f{H}"]).groupby(["coin", "win", f"cell{H}"]).head(1)
        v = sign * sub[f"f{H}"]
        n = len(v)
        if n < 3:
            return pd.Series({"n": n, "mean": v.mean() if n else np.nan, "t": np.nan})
        return pd.Series({"n": n, "mean": v.mean(), "t": v.mean() / (v.std(ddof=1) / np.sqrt(n))})

    fc = d[d["reg"] == "falling calm"]
    # horizons of the tested situation
    s = fc[(fc["z1lag2"] <= -2) & (fc["slide"] < 0)]
    b_ = fc[(fc["z1lag2"] <= -2) & (fc["slide"] >= 0)]
    out["fc_slide_by_horizon_short"] = pd.DataFrame({f"slide H{H}": summ(s, -1, H) for H in (5, 10, 20)} |
                                                    {f"bounce H{H}": summ(b_, -1, H) for H in (5, 10, 20)}).T
    # two-day slide with no sharp fall (brief's falsifier), graded
    nf = fc[(fc["z1lag2"] > -2) & (fc["z1lag2"] < 0)].copy()
    nf["q"] = pd.qcut(nf["slide2nofall"], 4, labels=False, duplicates="drop")
    out["fc_noSharpFall_slide_quartile_short"] = nf.groupby("q").apply(lambda g: summ(g, -1))
    # graded by depth of the sharp fall itself in falling calm
    sf = fc[fc["z1"] <= -1.5].copy()
    sf["band"] = pd.cut(sf["z1"], [-99, -3, -2, -1.5])
    out["fc_fall_depth_long"] = sf.groupby("band").apply(lambda g: summ(g, 1))
    # distance from 200d mean, quintiles, by regime (short side)
    d["dq"] = d.groupby("reg")["dist200"].transform(lambda x: pd.qcut(x, 4, labels=False, duplicates="drop"))
    res = {}
    for (reg, q), g in d.dropna(subset=["dq"]).groupby(["reg", "dq"]):
        if "unknown" in reg:
            continue
        res[(reg, int(q))] = summ(g, -1)
    out["dist200_quartile_by_regime_short"] = pd.DataFrame(res).T
    # 10-day scaled return quartiles in choppy agitated and choppy calm (short side)
    res = {}
    for reg in ["choppy agitated", "choppy calm", "rising calm"]:
        g = d[d["reg"] == reg].copy()
        g["q"] = pd.qcut(g["ret10z"], 4, labels=False, duplicates="drop")
        for q, gg in g.groupby("q"):
            res[(reg, int(q))] = summ(gg, -1)
    out["ret10z_quartile_short"] = pd.DataFrame(res).T
    # volatility ratio (20d vs 90d) in falling calm, short side
    g = fc.copy()
    g["q"] = pd.qcut(g["volratio"], 4, labels=False, duplicates="drop")
    out["fc_volratio_quartile_short"] = g.groupby("q").apply(lambda x: summ(x, -1))
    # the book's trades
    tr = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            if len(t):
                t = t.copy(); t["coin"] = coin; t["win"] = w; tr.append(t)
    if tr:
        T = pd.concat(tr, ignore_index=True)
        T["days"] = T["duration_minutes"] / 1440
        out["trades_summary"] = pd.Series({
            "n": len(T), "mean_net": T["net_profit_loss_percent"].mean(),
            "median_net": T["net_profit_loss_percent"].median(),
            "share_pos": (T["net_profit_loss_percent"] > 0).mean(),
            "mean_days": T["days"].mean(),
            "top3_sum": T["net_profit_loss_percent"].nlargest(3).sum(),
            "bottom3_sum": T["net_profit_loss_percent"].nsmallest(3).sum(),
            "total": T["net_profit_loss_percent"].sum()})
        out["trades_by_coin"] = T.groupby("coin")["net_profit_loss_percent"].agg(["count", "mean", "sum"])
    return out
