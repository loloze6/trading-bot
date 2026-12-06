def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    coin_mean = {}
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].values
            n = len(b)
            fwd = np.full(n, np.nan)
            fwd[:n-H] = c[H:] / c[:n-H] - 1
            b["fwd5"] = fwd
            fwd1 = np.full(n, np.nan); fwd1[:n-1] = c[1:]/c[:-1]-1
            b["fwd1"] = fwd1
            b["grid"] = (np.arange(n) % H) == 0
            allr += list(b.loc[b["grid"], "fwd5"].dropna())
            rng = (b["high"] - b["low"])
            b["rngmult"] = rng / rng.rolling(20, min_periods=20).mean()
            b["clv"] = (b["close"] - b["low"]) / rng.replace(0, np.nan)
            b["ret1"] = b["close"].pct_change()
            b["ret5"] = b["close"].pct_change(5)
            b["ret20"] = b["close"].pct_change(20)
            b["pos20"] = (b["close"] - b["low"].rolling(20).min()) / (b["high"].rolling(20).max() - b["low"].rolling(20).min())
            b["vol20"] = b["ret1"].rolling(20).std()
            b["vol60"] = b["ret1"].rolling(60).std()
            b["volratio"] = b["vol20"] / b["vol60"]
            b["volu"] = b["volume"] / b["volume"].rolling(20).mean()
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["coin"] = coin; b["win"] = w
            rows.append(b)
        coin_mean[coin] = np.mean(allr)
    df = pd.concat(rows, ignore_index=True)
    df["cm"] = df["coin"].map(coin_mean)
    df["ex5"] = df["fwd5"] - df["cm"]
    reg = df[(df["regime_trend"] == "choppy") & (df["regime_agitation"] == "calm")]
    g = reg[reg["grid"]].dropna(subset=["ex5"])
    out = {}
    out["n_regime_bars"] = len(reg); out["n_grid"] = len(g)
    feats = ["rngmult", "clv", "ret1", "ret5", "ret20", "pos20", "volratio", "volu", "vol20"]
    res = []
    for f in feats:
        s = g.dropna(subset=[f])
        r, p = stats.spearmanr(s[f], s["ex5"])
        # quintile spread
        q = pd.qcut(s[f].rank(method="first"), 5, labels=False)
        top = s["ex5"][q == 4]; bot = s["ex5"][q == 0]
        t = stats.ttest_ind(top, bot, equal_var=False).statistic
        res.append([f, len(s), round(r, 3), round(p, 4), round(top.mean()*100, 2), round(bot.mean()*100, 2), round(t, 2)])
    out["features_vs_ex5"] = pd.DataFrame(res, columns=["feat", "n", "spearman", "p", "Q5_ex%", "Q1_ex%", "t_Q5-Q1"])
    for f in ["rngmult", "clv", "ret20", "pos20", "volu"]:
        s = g.dropna(subset=[f])
        q = pd.qcut(s[f].rank(method="first"), 5, labels=False)
        out["quint_" + f] = s.groupby(q)["ex5"].agg(["count", "mean", lambda x: x.mean()/x.std()*np.sqrt(len(x))]).round(4)
    # range by clv cross
    s = g.dropna(subset=["rngmult", "clv"])
    s = s.assign(wide=s["rngmult"] > s["rngmult"].median(), clvhi=s["clv"] > 0.5)
    out["wide_x_clv"] = s.groupby(["wide", "clvhi"])["ex5"].agg(["count", "mean"]).round(4)
    out["by_weekday_ex5"] = g.groupby("wd")["ex5"].agg(["count", "mean"]).round(4)
    out["by_window_ex5"] = g.groupby("win")["ex5"].agg(["count", "mean"]).round(4)
    out["by_coin_ex5"] = g.groupby("coin")["ex5"].agg(["count", "mean"]).round(4)
    # book: fwd1 position return on regime days
    reg2 = reg.dropna(subset=["fwd1"])
    pos = reg2["postRebalance_current_allocation"]
    out["pos_gain_by_wd_bps"] = (reg2.assign(g=pos*reg2["fwd1"]).groupby("wd")["g"].mean()*1e4).round(2)
    return out
