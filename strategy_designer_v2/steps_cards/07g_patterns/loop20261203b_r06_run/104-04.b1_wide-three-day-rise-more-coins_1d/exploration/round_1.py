def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    h = 5
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; hi = b["high"]; lo = b["low"]; op = b["open"]
            rng = (hi - lo) / c
            mr20 = rng.rolling(20).mean()
            f = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "fwd": c.shift(-h) / c - 1,
                "r1": c.pct_change(1), "r3": c.pct_change(3), "r10": c.pct_change(10), "r20": c.pct_change(20),
                "rng3": (hi.rolling(3).max() - lo.rolling(3).min()) / c / mr20,
                "rng1": rng / mr20,
                "clv": (c - lo) / (hi - lo).replace(0, np.nan),
                "clv3": (c - lo.rolling(3).min()) / (hi.rolling(3).max() - lo.rolling(3).min()).replace(0, np.nan),
                "dhi20": c / hi.rolling(20).max() - 1,
                "vol": volume_ratio if False else b["volume"] / b["volume"].rolling(20).mean(),
                "sd20": c.pct_change().rolling(20).std(),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "fc": b["forecast"],
                "ra": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated"),
            })
            f["fwd_s"] = f["fwd"] / (f["sd20"] * np.sqrt(h))
            rows.append(f)
    d = pd.concat(rows, ignore_index=True)
    mean_drift = d[d.pos % h == 0].groupby("coin")["fwd"].mean()
    d["ex"] = d["fwd"] - d["coin"].map(mean_drift)
    g = d[(d.pos % h == 0) & d.ra & d.fwd.notna()].copy()
    out = {}
    out["n_cases_ra_grid"] = len(g)
    out["ra_mean_ex"] = float(g.ex.mean())
    res = {}
    for col in ["r1", "r3", "r10", "r20", "rng3", "rng1", "clv", "clv3", "dhi20", "vol", "sd20"]:
        x = g[[col, "ex"]].dropna()
        q = pd.qcut(x[col], 3, labels=False, duplicates="drop")
        top = x.ex[q == q.max()]; bot = x.ex[q == 0]
        t = stats.ttest_ind(top, bot, equal_var=False).statistic
        rho = stats.spearmanr(x[col], x.ex).correlation
        res[col] = {"n": len(x), "bot_mean": bot.mean(), "mid_mean": x.ex[q == 1].mean(), "top_mean": top.mean(),
                    "t_top_bot": t, "spearman": rho}
    out["tercile_ex_by_feature"] = pd.DataFrame(res).T
    wd = g.groupby("wd")["ex"].agg(["count", "mean", "std"]); wd["t"] = wd["mean"] / (wd["std"] / np.sqrt(wd["count"]))
    out["by_weekday"] = wd
    out["by_coin"] = g.groupby("coin")["ex"].agg(["count", "mean"])
    out["by_window"] = g.groupby("win")["ex"].agg(["count", "mean"])
    # within r3>0 subset: rng3 vs ex, and clv3
    s = g[g.r3 > 0]
    out["r3pos_n_mean"] = f"{len(s)} {s.ex.mean():.4f}; r3<=0: {len(g[g.r3<=0])} {g[g.r3<=0].ex.mean():.4f}"
    # book days
    dd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            dd.append(x.assign(coin=coin, win=w))
    dd = pd.concat(dd)
    dd["wd"] = pd.to_datetime(dd["day"]).dt.weekday
    bw = dd.groupby("wd")["book_return"].agg(["count", "mean"])
    out["book_by_weekday"] = bw
    return out
