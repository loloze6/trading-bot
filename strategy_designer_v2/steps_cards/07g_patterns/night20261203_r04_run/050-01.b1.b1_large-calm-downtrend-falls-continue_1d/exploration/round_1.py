def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H = 5
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        r_all = []
        for w, b in wins.items():
            c = b["close"].values
            for i in range(0, len(c) - H, H):
                r_all.append(c[i + H] / c[i] - 1)
        drift[coin] = np.mean(r_all) if r_all else 0.0
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]
            r1 = c.pct_change()
            sd30 = r1.rolling(30).std()
            sd10 = r1.rolling(10).std()
            b["z7"] = (c / c.shift(7) - 1) / (sd30 * np.sqrt(7))
            b["z3"] = (c / c.shift(3) - 1) / (sd30 * np.sqrt(3))
            b["z1"] = r1 / sd30
            b["z14"] = (c / c.shift(14) - 1) / (sd30 * np.sqrt(14))
            b["z28"] = (c / c.shift(28) - 1) / (sd30 * np.sqrt(28))
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            b["clv"] = (b["close"] - b["low"]) / rng
            b["wide"] = (rng / c) / sd30
            hi20 = b["high"].rolling(20).max(); lo20 = b["low"].rolling(20).min()
            b["pos20"] = (c - lo20) / (hi20 - lo20)
            b["volratio"] = sd10 / sd30
            b["dd20"] = (c / hi20 - 1) / (sd30 * np.sqrt(20))
            b["fwd"] = c.shift(-H) / c - 1
            b["xs"] = -(b["fwd"] - drift[coin])
            b["fwd1"] = c.shift(-1) / c - 1
            b["grid"] = (np.arange(len(b)) % H == 0)
            b["coin"] = coin; b["win"] = w
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            b["fc"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm")
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    g = df[df.grid & df.fc & df.fwd.notna()]
    out = {"n_grid_fc": len(g), "share_fc_bars": float(df.fc.mean()),
           "fc_mean_xs": float(g.xs.mean()), "fc_t": float(stats.ttest_1samp(g.xs, 0).statistic)}
    def q(col, k=5):
        s = g.dropna(subset=[col])
        lab = pd.qcut(s[col], k, duplicates="drop")
        r = s.groupby(lab, observed=True)["xs"].agg(["count", "mean", "std"])
        r["t"] = r["mean"] / (r["std"] / np.sqrt(r["count"]))
        r["corr_all"] = stats.spearmanr(s[col], s["xs"]).correlation
        return r.round(4)
    for col in ["z7", "z3", "z1", "z14", "z28", "clv", "wide", "pos20", "volratio", "dd20"]:
        out["q_" + col] = q(col)
    r = g.groupby("wd")["xs"].agg(["count", "mean"]); out["weekday"] = r.round(4)
    out["year"] = g.groupby("yr")["xs"].agg(["count", "mean"]).round(4)
    out["coin"] = g.groupby("coin")["xs"].agg(["count", "mean"]).round(4)
    # book: position vs outcomes
    d = df[df.fc & df.fwd1.notna()].copy()
    d["pos"] = d["postRebalance_current_allocation"]
    d["pnl"] = d["pos"] * d["fwd1"]
    out["book_inpos_share"] = float((d.pos != 0).mean())
    out["book_pnl_by_z7q"] = d[d.pos != 0].groupby(pd.qcut(d.loc[d.pos != 0, "z7"], 4), observed=True)["pnl"].agg(["count", "mean"]).round(5)
    return out
