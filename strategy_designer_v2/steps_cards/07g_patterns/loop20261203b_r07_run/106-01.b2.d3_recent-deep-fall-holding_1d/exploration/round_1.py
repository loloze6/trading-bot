def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    H = [3, 5, 10]
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allr = {h: [] for h in H}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(c)
            for h in H:
                for i in range(0, n - h, h):
                    allr[h].append(c[i + h] / c[i] - 1)
        drift[coin] = {h: np.mean(allr[h]) for h in H}
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]
            r1 = c.pct_change()
            hi10 = b["high"].rolling(10).max(); lo10 = b["low"].rolling(10).min()
            hi20 = b["high"].rolling(20).max(); lo20 = b["low"].rolling(20).min()
            f = pd.DataFrame({
                "coin": coin, "w": w,
                "inreg": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated"),
                "r1": r1,
                "r3": c / c.shift(3) - 1,
                "r10": c / c.shift(10) - 1,
                "r20": c / c.shift(20) - 1,
                "pos10": (c - lo10) / (hi10 - lo10),
                "pos20": (c - lo20) / (hi20 - lo20),
                "maxfall10": (-r1).rolling(10).max(),
                "maxrise10": r1.rolling(10).max(),
                "vol10": r1.rolling(10).std(),
                "vol30": r1.rolling(30).std(),
                "clv": (c - b["low"]) / (b["high"] - b["low"]),
                "rng": (b["high"] - b["low"]) / c.shift(1),
                "volu": b["volume"] / b["volume"].rolling(20).mean(),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "fc": b["forecast"],
                "alloc": b["postRebalance_current_allocation"],
            })
            f["vratio"] = f["vol10"] / f["vol30"]
            n = len(c)
            for h in H:
                fw = c.shift(-h) / c - 1
                g = np.zeros(n, bool); g[0:n:h] = True
                f[f"x{h}"] = np.where(g, fw - drift[coin][h], np.nan)
            f["x1all"] = c.shift(-1) / c - 1 - 0  # all bars
            rows.append(f)
    d = pd.concat(rows, ignore_index=True)
    reg = d[d["inreg"]]
    out["n_inreg_by_coin"] = reg.groupby("coin").size()
    feats = ["r1", "r3", "r10", "r20", "pos10", "pos20", "maxfall10", "maxrise10", "vol10", "vratio", "clv", "rng", "volu", "fc"]
    res = []
    for h in H:
        for ft in feats:
            s = reg[[ft, f"x{h}"]].dropna()
            if len(s) < 30: continue
            rho, p = stats.spearmanr(s[ft], s[f"x{h}"])
            q = pd.qcut(s[ft].rank(method="first"), 3, labels=False)
            top = s[f"x{h}"][q == 2]; bot = s[f"x{h}"][q == 0]
            t = stats.ttest_ind(top, bot, equal_var=False).statistic
            res.append({"h": h, "feat": ft, "n": len(s), "rho": round(rho, 3), "p": round(p, 4),
                        "top_mean": round(top.mean(), 4), "bot_mean": round(bot.mean(), 4), "t_top_bot": round(t, 2)})
    out["feature_vs_excess_inregime"] = pd.DataFrame(res)
    # weekday, in regime, 1d excess return
    reg2 = reg.copy()
    reg2["y1"] = reg2["x1all"]
    out["weekday_1d"] = reg2.groupby("wd")["y1"].agg(["count", "mean", lambda x: x.mean() / x.std() * np.sqrt(len(x))])
    # book daily return in regime
    bk = []
    for coin, wins in data["days"].items():
        for w, dd in wins.items():
            bb = data["bars"][coin][w]
            m = ((bb["regime_trend"] == "choppy") & (bb["regime_agitation"] == "agitated")).values
            dd = dd.copy(); dd["inreg_prev"] = pd.Series(m).shift(1).values[:len(dd)] if len(dd) == len(bb) else np.nan
            dd["coin"] = coin; dd["w"] = w
            bk.append(dd)
    bk = pd.concat(bk)
    br = bk[bk["inreg_prev"] == True]
    out["book_inreg_by_window"] = br.groupby("w")[["book_return", "coin_return"]].agg(["count", "mean"])
    out["book_inreg_by_coin"] = br.groupby("coin")[["book_return", "coin_return"]].mean()
    return out
