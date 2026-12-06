def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    H = 7
    allret7 = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            vol30 = r1.rolling(30, min_periods=20).std()
            b["ssr14"] = (c / c.shift(14) - 1) / (vol30 * np.sqrt(14))
            b["ssr3"] = (c / c.shift(3) - 1) / (vol30 * np.sqrt(3))
            b["r1z"] = r1 / vol30
            hi20 = b["high"].rolling(20, min_periods=10).max()
            lo20 = b["low"].rolling(20, min_periods=10).min()
            b["pos20"] = (c - lo20) / (hi20 - lo20)
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            b["clv"] = (c - b["low"]) / rng
            b["rngz"] = (rng / c) / (r1.abs().rolling(30, min_periods=20).mean())
            v = b["volume"].astype(float)
            b["volz"] = v / v.rolling(30, min_periods=20).mean()
            b["vol_ratio"] = r1.rolling(10).std() / vol30
            b["fwd"] = c.shift(-H) / c - 1
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["cc"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            grid = b.iloc[::H]
            allret7 += list(grid["fwd"].dropna())
            g = grid[grid["cc"]].copy()
            g["coin"] = coin; g["win"] = w
            rows.append(g)
    d = pd.concat(rows)
    drift = np.mean(allret7)
    d = d.dropna(subset=["fwd"])
    d["u"] = d["fwd"] - drift
    out["n_cc_grid_cases, drift7, mean_u, t"] = pd.Series({"n": len(d), "drift": drift, "mean_u": d["u"].mean(),
        "t": stats.ttest_1samp(d["u"], 0).statistic})
    res = {}
    for f in ["ssr14", "ssr3", "r1z", "pos20", "clv", "rngz", "volz", "vol_ratio"]:
        x = d.dropna(subset=[f])
        q = pd.qcut(x[f], 5, labels=False, duplicates="drop")
        m = x.groupby(q)["u"].agg(["mean", "count"])
        top = x[q == q.max()]["u"]; bot = x[q == q.min()]["u"]
        res[f] = list(np.round(m["mean"].values, 4)) + [round(stats.ttest_ind(top, bot, equal_var=False).statistic, 2),
                 round(stats.spearmanr(x[f], x["u"]).correlation, 3)]
    out["quintile mean u (q1..q5), t top-bot, spearman"] = pd.DataFrame(res).T
    out["by weekday u"] = d.groupby("wd")["u"].agg(["mean", "count"])
    out["by coin u"] = d.groupby("coin")["u"].agg(["mean", "count"])
    # book on cc days
    dd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            b = data["bars"][coin][w]
            x = x.copy()
            x["pos"] = b["postRebalance_current_allocation"].values[:len(x)] if len(b) == len(x) else np.nan
            x["cc"] = ((b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")).values[:len(x)]
            x["coin"] = coin; x["win"] = w
            x["nextret"] = x["coin_return"].shift(-1)
            x["wd"] = pd.to_datetime(x["day"]).dt.weekday
            dd.append(x)
    D = pd.concat(dd)
    C = D[D["cc"]].dropna(subset=["nextret"])
    C["bookret"] = C["pos"] * C["nextret"]
    out["cc coin-days: n, share pos>0, mean nextret, mean nextret in pos, out of pos"] = pd.Series({
        "n": len(C), "inpos": (C["pos"] > 0).mean(), "mean_next": C["nextret"].mean(),
        "next_inpos": C.loc[C["pos"] > 0, "nextret"].mean(), "next_out": C.loc[C["pos"] <= 0, "nextret"].mean(),
        "t_in_minus_out": stats.ttest_ind(C.loc[C["pos"] > 0, "nextret"], C.loc[C["pos"] <= 0, "nextret"], equal_var=False).statistic})
    out["cc next-day ret by window"] = C.groupby("win")["nextret"].agg(["mean", "count"])
    out["cc next-day ret by weekday"] = C.groupby("wd")["nextret"].agg(["mean", "count"])
    return out
