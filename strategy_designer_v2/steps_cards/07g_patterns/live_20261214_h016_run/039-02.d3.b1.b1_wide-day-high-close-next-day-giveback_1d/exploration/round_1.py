def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True).copy()
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]
            d = pd.DataFrame({"coin": coin, "win": w})
            d["pos"] = np.arange(len(b))
            d["ts"] = pd.to_datetime(b["timestamp"])
            d["clv"] = (c - (h + l) / 2) / (h - l).replace(0, np.nan)
            d["mid_pct"] = (c - (h + l) / 2) / c
            d["rng"] = (h - l) / c
            d["r1"] = c / c.shift(1) - 1
            d["r3"] = c / c.shift(3) - 1
            d["r5"] = c / c.shift(5) - 1
            d["r10"] = c / c.shift(10) - 1
            d["r20"] = c / c.shift(20) - 1
            d["vol20"] = d["r1"].rolling(20).std()
            d["rng_rel"] = d["rng"] / d["rng"].rolling(20).mean()
            d["vrel"] = b["volume"] / b["volume"].rolling(20).mean()
            d["dhigh20"] = c / h.rolling(20).max() - 1
            d["dlow20"] = c / l.rolling(20).min() - 1
            d["ma20"] = c / c.rolling(20).mean() - 1
            d["upper_wick"] = (h - np.maximum(o, c)) / c
            d["body"] = (c - o) / c
            for k in (1, 3, 5):
                d[f"f{k}"] = c.shift(-k) / c - 1
            d["reg"] = b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str)
            d["alloc"] = b["postRebalance_current_allocation"]
            d["fc"] = b["forecast"]
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    # coin mean returns over all windows (per horizon, grid)
    drift = {}
    for k in (1, 3, 5):
        g = D[D["pos"] % k == 0]
        drift[k] = g.groupby("coin")[f"f{k}"].mean()
    for k in (1, 3, 5):
        D[f"x{k}"] = D[f"f{k}"] - D["coin"].map(drift[k])
    out = {}
    out["regime counts"] = D["reg"].value_counts()
    CA = D[D["reg"] == "choppy agitated"].copy()
    out["CA n by coin"] = CA["coin"].value_counts()
    feats = ["clv", "mid_pct", "rng", "rng_rel", "r1", "r3", "r5", "r10", "r20", "vol20", "vrel", "dhigh20", "dlow20", "ma20", "upper_wick", "body"]
    res = []
    for k in (1, 3, 5):
        g = CA[CA["pos"] % k == 0]
        for f in feats:
            s = g[[f, f"x{k}", "ts"]].dropna()
            if len(s) < 50: continue
            # quintiles
            q = pd.qcut(s[f].rank(method="first"), 5, labels=False)
            top = s[f"x{k}"][q == 4]; bot = s[f"x{k}"][q == 0]
            t = stats.ttest_ind(top, bot, equal_var=False).statistic
            rho = stats.spearmanr(s[f], s[f"x{k}"]).correlation
            res.append({"h": k, "feat": f, "n": len(s), "rho": round(rho, 3),
                        "top_q_mean%": round(top.mean() * 100, 2), "bot_q_mean%": round(bot.mean() * 100, 2),
                        "t_top_minus_bot": round(t, 2),
                        "t_top_alone": round(top.mean() / top.std() * np.sqrt(len(top)), 2)})
    out["CA features vs excess fwd"] = pd.DataFrame(res)
    # all-regime comparison for 1d, a few feats
    res2 = []
    for reg, g in D[D["reg"].str.contains("agitated|calm")].groupby("reg"):
        for f in ["clv", "r1", "r5", "r10", "dhigh20", "vrel"]:
            s = g[[f, "x1"]].dropna()
            if len(s) < 100: continue
            q = pd.qcut(s[f].rank(method="first"), 5, labels=False)
            t = stats.ttest_ind(s["x1"][q == 4], s["x1"][q == 0], equal_var=False).statistic
            res2.append({"reg": reg, "feat": f, "n": len(s), "top-bot%": round((s["x1"][q == 4].mean() - s["x1"][q == 0].mean()) * 100, 2), "t": round(t, 2)})
    out["by regime 1d top-bot"] = pd.DataFrame(res2)
    # weekday in CA
    CA["wd"] = CA["ts"].dt.weekday
    wd = CA.groupby("wd")["x1"].agg(["count", "mean", "std"])
    wd["t"] = wd["mean"] / wd["std"] * np.sqrt(wd["count"])
    out["CA weekday x1"] = wd.round(4)
    # book short positions outcome by clv quintile
    act = CA[CA["alloc"] < 0].dropna(subset=["x1"])
    out["book active n, mean short pnl%"] = f"{len(act)}, {(-act['alloc']*act['f1']).mean()*100:.3f}"
    return out
