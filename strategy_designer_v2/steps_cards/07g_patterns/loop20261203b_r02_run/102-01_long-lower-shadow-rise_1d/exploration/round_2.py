def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H = 3
    out = {}
    frames = []
    for coin, wins in data["bars"].items():
        cf = []
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            n = len(b)
            c = b["close"].astype(float); o = b["open"].astype(float)
            hi = b["high"].astype(float); lo = b["low"].astype(float)
            rng = hi - lo
            ar20 = rng.rolling(20, min_periods=20).mean()
            r1 = c.pct_change()
            vol20 = r1.rolling(20, min_periods=15).std()
            f = pd.DataFrame(index=range(n))
            f["coin"] = coin; f["win"] = w
            f["lw"] = (np.minimum(o, c) - lo) / ar20
            f["uw"] = (hi - np.maximum(o, c)) / ar20
            f["body"] = (c - o) / ar20
            f["clv"] = (c - lo) / rng.replace(0, np.nan)
            f["d1z"] = r1 / vol20
            f["r5z"] = (c / c.shift(5) - 1) / (vol20 * np.sqrt(5))
            f["r10z"] = (c / c.shift(10) - 1) / (vol20 * np.sqrt(10))
            f["r20z"] = (c / c.shift(20) - 1) / (vol20 * np.sqrt(20))
            f["rng_rel"] = rng / ar20
            hh = hi.rolling(20).max(); ll = lo.rolling(20).min()
            f["pos20"] = (c - ll) / (hh - ll)
            f["vol_ratio"] = r1.rolling(10).std() / r1.rolling(60, min_periods=40).std()
            f["volu_rel"] = b["volume"].astype(float) / b["volume"].astype(float).rolling(20).mean()
            ts = pd.to_datetime(b["timestamp"])
            f["wd"] = ts.dt.dayofweek.values
            f["dayi"] = ts.dt.floor("D").astype("int64").values
            for h in (1, 3, 5, 10):
                f["fwd%d" % h] = c.shift(-h) / c - 1
                f["grid%d" % h] = (np.arange(n) % h == 0)
            f["cc"] = ((b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")).values
            f["alloc"] = b["postRebalance_current_allocation"].astype(float).values
            cf.append(f)
        F = pd.concat(cf, ignore_index=True)
        for h in (1, 3, 5, 10):
            drift = F.loc[F["grid%d" % h], "fwd%d" % h].dropna().mean()
            F["ex%d" % h] = F["fwd%d" % h] - drift
        frames.append(F)
    D = pd.concat(frames, ignore_index=True)

    def ct(x, col):
        # day-clustered t
        s = x.groupby("dayi")[col].sum()
        nd = len(s); m = x[col].mean()
        if nd < 3: return np.nan
        tot = x[col].sum() / nd
        se = np.sqrt(((s - tot) ** 2).sum() / (nd - 1) / nd)
        return tot / se

    G = D[D["grid3"] & D["cc"]].dropna(subset=["ex3"])
    out["cc_grid3"] = pd.Series({"n": len(G), "days": G["dayi"].nunique(),
                                 "mean_ex3": G["ex3"].mean(), "t_day": ct(G, "ex3")}).round(4)

    def qtab(col, q=5):
        x = G.dropna(subset=[col]).copy()
        x["q"] = pd.qcut(x[col].rank(method="first"), q, labels=False)
        rows = []
        for k, g in x.groupby("q"):
            rows.append([g[col].min(), g[col].max(), len(g), g["ex3"].mean(), ct(g, "ex3")])
        t = pd.DataFrame(rows, columns=["lo", "hi", "n", "mean_ex3", "t_day"])
        rho = stats.spearmanr(x[col], x["ex3"])
        t.loc["spear"] = [rho.correlation, rho.pvalue, len(x), np.nan, np.nan]
        return t.round(4)
    for col in ["lw", "uw", "body", "clv", "d1z", "r5z", "r10z", "r20z", "rng_rel", "pos20", "vol_ratio", "volu_rel"]:
        try:
            out["q_" + col] = qtab(col)
        except Exception as e:
            out["q_" + col] = str(e)[:80]

    # horizons of lower wick in cc
    hz = []
    for h in (1, 3, 5, 10):
        x = D[D["grid%d" % h] & D["cc"]].dropna(subset=["ex%d" % h, "lw"])
        top = x[x["lw"] >= x["lw"].quantile(0.8)]
        rho = stats.spearmanr(x["lw"], x["ex%d" % h])
        hz.append([h, len(x), x["ex%d" % h].mean(), len(top), top["ex%d" % h].mean(), ct(top, "ex%d" % h), rho.correlation, rho.pvalue])
    out["lw_horizons_cc"] = pd.DataFrame(hz, columns=["h", "n", "mean_all", "n_top", "mean_top", "t_top", "rho", "p"]).round(4)

    # weekday in cc, horizon 1
    G1 = D[D["cc"]].dropna(subset=["ex1"])
    wd = []
    for k, g in G1.groupby("wd"):
        wd.append([k, len(g), g["ex1"].mean(), ct(g, "ex1")])
    out["weekday_cc_h1"] = pd.DataFrame(wd, columns=["wd", "n", "mean_ex1", "t"]).round(4)
    out["by_coin_cc_h3"] = G.groupby("coin")["ex3"].agg(["size", "mean"]).round(4)
    out["by_window_cc_h3"] = G.groupby("win")["ex3"].agg(["size", "mean"]).round(4)

    # positions: days in a position vs not, next-day excess in cc
    x = D[D["cc"]].dropna(subset=["ex1"])
    out["pos_vs_flat_h1"] = x.groupby(x["alloc"] > 0)["ex1"].agg(["size", "mean"]).round(5)

    # trades
    tr = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            if len(t): tr.append(t.assign(coin=coin))
    if tr:
        T = pd.concat(tr, ignore_index=True)
        T["dur_d"] = T["duration_minutes"] / 1440
        out["trades"] = pd.Series({"n": len(T), "mean_pl": T["profit_loss_percent"].mean(),
                                   "mean_net": T["net_profit_loss_percent"].mean(),
                                   "win_rate": (T["net_profit_loss_percent"] > 0).mean(),
                                   "median_dur_d": T["dur_d"].median()}).round(4)
        T["fq"] = pd.qcut(T["entry_forecast"].rank(method="first"), 4, labels=False)
        out["trades_by_entry_fc"] = T.groupby("fq").agg(fc_lo=("entry_forecast", "min"), n=("net_profit_loss_percent", "size"),
                                                        net=("net_profit_loss_percent", "mean")).round(4)
    return out
