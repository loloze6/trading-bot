def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            b["d20"] = c / c.rolling(20, min_periods=20).mean() - 1
            b["r5"] = c / c.shift(5) - 1
            b["r20"] = c / c.shift(20) - 1
            b["hi50"] = c / c.rolling(50, min_periods=20).max() - 1
            lr = np.log(c).diff()
            b["vol10"] = lr.rolling(10).std()
            b["vol60"] = lr.rolling(60).std()
            b["vr"] = b["vol10"] / b["vol60"]
            rng = (b["high"] - b["low"]) / c
            b["rng_rel"] = rng / rng.rolling(20).mean()
            b["clv"] = (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            for h in (5, 15):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    # coin drift per horizon, grid over all windows
    for h in (5, 15):
        g = df[(df["pos"] % h == 0)]
        drift = g.groupby("coin")[f"f{h}"].mean()
        df[f"x{h}"] = df[f"f{h}"] - df["coin"].map(drift)
    res = {}
    for h in (5, 15):
        g = df[(df["pos"] % h == 0) & df["rc"] & df[f"x{h}"].notna()].copy()
        res[f"n_grid_rc_h{h}"] = len(g)
        tab = []
        for feat in ["d20", "r5", "r20", "hi50", "vr", "rng_rel", "clv"]:
            s = g[[feat, f"x{h}"]].dropna()
            if len(s) < 20: continue
            q = pd.qcut(s[feat].rank(method="first"), 3, labels=False)
            m = s.groupby(q)[f"x{h}"].mean()
            lo = s[q == 0][f"x{h}"]; hi = s[q == 2][f"x{h}"]
            t = stats.ttest_ind(hi, lo, equal_var=False).statistic
            rho = stats.spearmanr(s[feat], s[f"x{h}"]).correlation
            tab.append([feat, len(s), m.iloc[0], m.iloc[1], m.iloc[2], t, rho])
        res[f"tercile_h{h}"] = pd.DataFrame(tab, columns=["feat","n","lo","mid","hi","t_hi_lo","spearman"]).round(4)
        wd = g.groupby("wd")[f"x{h}"].agg(["count","mean"]).round(4)
        res[f"weekday_h{h}"] = wd
    # daily all rising calm days: next-day return by weekday and by d20 sign
    d = df[df["rc"]].copy()
    d["n1"] = d["close"].shift(-1) / d["close"] - 1
    d.loc[d["pos"] == d.groupby(["coin","win"])["pos"].transform("max"), "n1"] = np.nan
    res["rc_next1_by_wd"] = d.groupby("wd")["n1"].agg(["count","mean","std"]).assign(t=lambda x: x["mean"]/(x["std"]/np.sqrt(x["count"]))).round(4)
    # book daily: largest days context
    bk = []
    for coin, wins in data["days"].items():
        for w, dd in wins.items():
            dd = dd.copy(); dd["coin"] = coin; bk.append(dd)
    bk = pd.concat(bk)
    res["book_ret_quantiles"] = bk["book_return"].describe().round(4)
    # trades
    tr = pd.concat([t.assign(coin=c) for c, ws in data["trades"].items() for t in ws.values()])
    tr["dur_d"] = tr["duration_minutes"] / 1440
    res["trades"] = tr.groupby(pd.qcut(tr["entry_forecast"].rank(method="first"), 3, labels=False)).agg(n=("net_profit_loss_percent","count"), pnl=("net_profit_loss_percent","mean"), dur=("dur_d","mean")).round(3)
    res["rc_share_by_coin"] = df.groupby("coin")["rc"].mean().round(3)
    return res
