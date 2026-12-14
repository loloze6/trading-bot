def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float); o = b["open"].astype(float)
            d = pd.DataFrame(index=b.index)
            d["coin"] = coin; d["win"] = w
            d["pos"] = np.arange(len(b))
            d["ts"] = pd.to_datetime(b["timestamp"])
            d["day"] = d["ts"].dt.floor("D")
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
            d["vrel"] = b["volume"].astype(float) / b["volume"].astype(float).rolling(20).mean()
            d["dhigh20"] = c / h.rolling(20).max() - 1
            d["dlow20"] = c / l.rolling(20).min() - 1
            d["ma20"] = c / c.rolling(20).mean() - 1
            d["upper_wick"] = (h - np.maximum(o, c)) / c
            d["body"] = (c - o) / c
            for k in (1, 3, 5):
                d[f"f{k}"] = c.shift(-k) / c - 1
            d["reg"] = b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str)
            d["alloc"] = b["postRebalance_current_allocation"].astype(float)
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    for k in (1, 3, 5):
        g = D[D["pos"] % k == 0]
        dr = g.groupby("coin")[f"f{k}"].mean()
        D[f"x{k}"] = D[f"f{k}"] - D["coin"].map(dr)
    out = {}
    out["regime counts"] = D["reg"].value_counts()
    CA = D[D["reg"] == "choppy agitated"].copy()
    out["CA n by coin"] = CA["coin"].value_counts()

    def daytstat(s, col):
        ds = s.groupby("day")[col].sum()
        return ds.mean() / ds.std() * np.sqrt(len(ds)) if len(ds) > 2 else np.nan

    feats = ["clv", "mid_pct", "rng", "rng_rel", "r1", "r3", "r5", "r10", "r20", "vol20", "vrel", "dhigh20", "dlow20", "ma20", "upper_wick", "body"]
    res = []
    for k in (1, 3, 5):
        g = CA[CA["pos"] % k == 0]
        for f in feats:
            s = g[[f, f"x{k}", "day"]].dropna()
            if len(s) < 50: continue
            q = pd.qcut(s[f].rank(method="first"), 5, labels=False)
            top = s[q == 4]; bot = s[q == 0]
            t = stats.ttest_ind(top[f"x{k}"], bot[f"x{k}"], equal_var=False).statistic
            rho = stats.spearmanr(s[f], s[f"x{k}"]).correlation
            res.append({"h": k, "feat": f, "n": len(s), "rho": round(rho, 3),
                        "top%": round(top[f"x{k}"].mean() * 100, 2), "bot%": round(bot[f"x{k}"].mean() * 100, 2),
                        "t_tb": round(t, 2),
                        "t_top_day": round(daytstat(top, f"x{k}"), 2), "t_bot_day": round(daytstat(bot, f"x{k}"), 2)})
    out["CA features vs excess fwd"] = pd.DataFrame(res)

    res2 = []
    for reg, g in D.groupby("reg"):
        if "unknown" in reg: continue
        for f in ["clv", "r1", "r5", "r10", "dhigh20", "vrel", "rng_rel"]:
            s = g[[f, "x1"]].dropna()
            if len(s) < 100: continue
            q = pd.qcut(s[f].rank(method="first"), 5, labels=False)
            t = stats.ttest_ind(s["x1"][q == 4], s["x1"][q == 0], equal_var=False).statistic
            res2.append({"reg": reg, "feat": f, "n": len(s), "top-bot%": round((s["x1"][q == 4].mean() - s["x1"][q == 0].mean()) * 100, 2), "t": round(t, 2)})
    out["by regime 1d top-bot"] = pd.DataFrame(res2)

    CA["wd"] = CA["ts"].dt.weekday
    wd = CA.groupby("wd")["x1"].agg(["count", "mean", "std"])
    wd["t"] = wd["mean"] / wd["std"] * np.sqrt(wd["count"])
    out["CA weekday x1"] = wd.round(4)

    CA["yr"] = CA["ts"].dt.year
    act = CA[CA["alloc"] < 0].dropna(subset=["f1"]).copy()
    act["pnl"] = -act["alloc"] * act["f1"]
    out["book short n, mean pnl%"] = f"{len(act)}, {act['pnl'].mean()*100:.3f}"
    out["book short pnl by year"] = act.groupby("yr")["pnl"].agg(["count", "mean"]).round(4)
    out["book short pnl by coin"] = act.groupby("coin")["pnl"].agg(["count", "mean"]).round(4)
    # short-side candidates: up-trend stretch in CA (r10 top quintile, dhigh20 near 0), 3/5d
    res3 = []
    for k in (1, 3, 5):
        g = CA[CA["pos"] % k == 0]
        for f in ["r5", "r10", "r20", "ma20", "dhigh20", "vrel", "rng_rel"]:
            s = g[[f, f"x{k}", "day"]].dropna()
            if len(s) < 50: continue
            q = pd.qcut(s[f].rank(method="first"), 3, labels=False)
            top = s[q == 2]
            res3.append({"h": k, "feat": f, "n_top3": len(top), "mean%": round(top[f"x{k}"].mean() * 100, 2),
                         "t_day": round(daytstat(top, f"x{k}"), 2), "days": top["day"].nunique()})
    out["CA top tercile excess"] = pd.DataFrame(res3)
    return out
