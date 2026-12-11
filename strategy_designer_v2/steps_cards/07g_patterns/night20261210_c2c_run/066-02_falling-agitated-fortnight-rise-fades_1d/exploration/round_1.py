def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        # drift: coin mean 5-bar return over all windows, grid
        allr = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - H, H)
            allr += list(c[idx + H] / c[idx] - 1)
        drift = np.mean(allr) if allr else 0.0
        sd5 = np.std(allr, ddof=1) if len(allr) > 2 else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; r = c.pct_change()
            f = pd.DataFrame({"coin": coin, "win": w})
            f["fwd"] = c.shift(-H) / c - 1 - drift
            f["fwdz"] = f["fwd"] / sd5
            vol30 = r.rolling(30).std()
            f["s14"] = (c / c.shift(14) - 1) / (vol30 * np.sqrt(14))
            f["s5"] = (c / c.shift(5) - 1) / (vol30 * np.sqrt(5))
            f["r1"] = r / vol30
            f["d14h"] = (c / c.rolling(14).max() - 1) / vol30
            f["d14l"] = (c / c.rolling(14).min() - 1) / vol30
            f["d60h"] = (c / c.rolling(60).max() - 1) / vol30
            f["vratio"] = r.rolling(7).std() / vol30
            rng = (b["high"] - b["low"])
            f["clv"] = ((c - b["low"]) / rng.replace(0, np.nan)).rolling(3).mean()
            f["range_z"] = (rng / c) / vol30
            f["volz"] = b["volume"] / b["volume"].rolling(30).mean()
            f["ma50"] = (c / c.rolling(50).mean() - 1) / vol30
            f["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            f["reg"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            f["grid"] = (np.arange(len(b)) % H == 0)
            f["ts"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(f)
    df = pd.concat(rows, ignore_index=True)
    g = df[df.reg & df.grid].dropna(subset=["fwd"])
    out = {"n_cases": len(g), "mean_fwd": g.fwd.mean(), "t_fwd": stats.ttest_1samp(g.fwd, 0).statistic}
    feats = ["s14", "s5", "r1", "d14h", "d14l", "d60h", "vratio", "clv", "range_z", "volz", "ma50"]
    res = {}
    for ft in feats:
        x = g[[ft, "fwd", "fwdz", "ts"]].dropna()
        # day-clustered regression of fwdz on standardized feature
        xs = (x[ft] - x[ft].mean()) / x[ft].std()
        beta = np.sum(xs * x.fwdz) / np.sum(xs ** 2)
        e = x.fwdz - x.fwdz.mean() - beta * xs
        sc = (xs * e).groupby(x.ts).sum()
        se = np.sqrt(np.sum(sc ** 2)) / np.sum(xs ** 2)
        q = pd.qcut(x[ft], 5, labels=False, duplicates="drop")
        qm = x.groupby(q).fwd.mean()
        res[ft] = {"n": len(x), "slope_z_per_sd": beta, "t_day": beta / se,
                   "q1": qm.iloc[0], "q3": qm.iloc[len(qm)//2], "q5": qm.iloc[-1]}
    out["features_vs_fwd5"] = pd.DataFrame(res).T
    out["by_coin"] = g.groupby("coin").fwd.agg(["count", "mean"])
    out["by_window"] = g.groupby("win").fwd.agg(["count", "mean"])
    out["by_weekday"] = g.groupby("wd").fwd.agg(["count", "mean", "std"])
    # book days in regime
    bd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            bd.append(d.assign(coin=coin, win=w))
    bd = pd.concat(bd)
    out["book_days_by_window"] = bd.groupby("win").book_return.agg(["count", "mean"])
    tr = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            if len(t): tr.append(t.assign(coin=coin))
    tr = pd.concat(tr)
    tr["dur_d"] = tr.duration_minutes / 1440
    out["trades_summary"] = tr.groupby("coin").agg(n=("profit_loss_percent", "size"),
        mean_pl=("profit_loss_percent", "mean"), mean_net=("net_profit_loss_percent", "mean"), dur=("dur_d", "mean"))
    return out
