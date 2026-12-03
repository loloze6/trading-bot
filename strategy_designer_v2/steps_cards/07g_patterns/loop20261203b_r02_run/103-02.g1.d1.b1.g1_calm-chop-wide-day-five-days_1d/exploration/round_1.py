def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        # coin mean 5-bar return over all windows (holding)
        allr = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - H, H)
            allr += list(c[idx + H] / c[idx] - 1)
        mu = np.mean(allr) if allr else np.nan
        allr1 = []
        for w, b in wins.items():
            c = b["close"].values
            allr1 += list(c[1:] / c[:-1] - 1)
        mu1 = np.mean(allr1)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            rng = (b["high"] - b["low"])
            rr = rng / rng.rolling(20).mean() - 1
            c = b["close"]
            ret1 = c / c.shift(1) - 1
            ret5p = c / c.shift(5) - 1
            ret20p = c / c.shift(20) - 1
            clv = (c - b["low"]) / rng.replace(0, np.nan)
            volr = b["volume"] / b["volume"].rolling(20).mean()
            vol20 = ret1.rolling(20).std()
            hi20 = b["high"].rolling(20).max(); lo20 = b["low"].rolling(20).min()
            pos20 = (c - lo20) / (hi20 - lo20)
            fwd5 = c.shift(-H) / c - 1
            fwd1 = c.shift(-1) / c - 1
            ts = pd.to_datetime(b["timestamp"])
            for i in range(0, len(b) - H, H):
                if b.loc[i, "regime_trend"] == "choppy" and b.loc[i, "regime_agitation"] == "calm":
                    rows.append(dict(coin=coin, win=w, day=ts[i].normalize(), wd=ts[i].weekday(), yr=ts[i].year,
                        ex=fwd5[i] - mu, rr=rr[i], ret1=ret1[i], ret5p=ret5p[i], ret20p=ret20p[i], clv=clv[i],
                        volr=volr[i], vol20=vol20[i], pos20=pos20[i], fc=b.loc[i, "forecast"],
                        ex1=fwd1[i] - mu1))
    d = pd.DataFrame(rows)
    out = {"n_cases": len(d), "n_days": d["day"].nunique(), "mean_ex": d["ex"].mean(),
           "t_ex": stats.ttest_1samp(d["ex"].dropna(), 0).statistic}
    corr = {}
    for f in ["rr", "ret1", "ret5p", "ret20p", "clv", "volr", "vol20", "pos20", "fc"]:
        s = d[[f, "ex"]].dropna()
        r, p = stats.spearmanr(s[f], s["ex"])
        sl = stats.linregress(s[f], s["ex"])
        corr[f] = dict(n=len(s), spearman=r, p=p, ols_t=sl.slope / sl.stderr)
    out["corr_with_ex5"] = pd.DataFrame(corr).T
    for f in ["rr", "ret5p", "ret20p", "clv", "volr", "pos20"]:
        s = d[[f, "ex"]].dropna()
        q = pd.qcut(s[f], 4, labels=False, duplicates="drop")
        g = s.groupby(q)["ex"].agg(["count", "mean", "std"])
        g["t"] = g["mean"] / (g["std"] / np.sqrt(g["count"]))
        g["fmid"] = s.groupby(q)[f].median()
        out["q_" + f] = g
    g = d.groupby("coin")["ex"].agg(["count", "mean"]); out["by_coin"] = g
    g = d.groupby("yr")["ex"].agg(["count", "mean"]); out["by_year"] = g
    g = d.groupby("wd")["ex"].agg(["count", "mean"]); out["by_weekday"] = g
    # interaction width x clv
    s = d.dropna(subset=["rr", "clv"])
    s["wide"] = (s["rr"] > s["rr"].median()).astype(int)
    s["clvh"] = (s["clv"] > 0.5).astype(int)
    out["wide_x_clv"] = s.groupby(["wide", "clvh"])["ex"].agg(["count", "mean"])
    s = d.dropna(subset=["rr", "ret20p"])
    s["wide"] = (s["rr"] > s["rr"].median()).astype(int)
    s["up20"] = (s["ret20p"] > 0).astype(int)
    out["wide_x_ret20"] = s.groupby(["wide", "up20"])["ex"].agg(["count", "mean"])
    # book: largest daily gains/losses context
    dd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            x = x.copy(); x["coin"] = coin; dd.append(x)
    dd = pd.concat(dd)
    dd = dd.dropna(subset=["book_return"])
    act = dd[dd["book_return"] != 0]
    out["book_days_active"] = len(act)
    out["book_mean_active_bps"] = act["book_return"].mean() * 1e4
    out["book_top5pct_sum_share"] = act["book_return"].nlargest(max(1, len(act)//20)).sum() / act["book_return"].sum()
    return out
