def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].values.astype(float)
            idx = np.arange(0, len(c) - H, H)
            if len(idx):
                allr += list(c[idx + H] / c[idx] - 1)
        drift = float(np.mean(allr)) if allr else 0.0
        sd5 = float(np.std(allr, ddof=1)) if len(allr) > 2 else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); r = c.pct_change()
            f = pd.DataFrame(index=b.index)
            f["coin"] = coin; f["win"] = w
            f["fwd"] = c.shift(-H) / c - 1 - drift
            f["fwdz"] = f["fwd"] / sd5
            f["fwd1"] = c.shift(-1) / c - 1
            vol30 = r.rolling(30).std()
            f["s14"] = (c / c.shift(14) - 1) / (vol30 * np.sqrt(14))
            f["s5"] = (c / c.shift(5) - 1) / (vol30 * np.sqrt(5))
            f["s30"] = (c / c.shift(30) - 1) / (vol30 * np.sqrt(30))
            f["r1"] = r / vol30
            f["d14h"] = (c / c.rolling(14).max() - 1) / vol30
            f["d14l"] = (c / c.rolling(14).min() - 1) / vol30
            f["d60h"] = (c / c.rolling(60).max() - 1) / vol30
            f["vratio"] = r.rolling(7).std() / vol30
            rng = (b["high"] - b["low"]).astype(float)
            f["clv"] = ((c - b["low"]) / rng.replace(0, np.nan)).rolling(3).mean()
            f["range_z"] = (rng / c) / vol30
            f["volz"] = b["volume"].astype(float) / b["volume"].astype(float).rolling(30).mean()
            f["ma50"] = (c / c.rolling(50).mean() - 1) / vol30
            f["upshare10"] = (r > 0).astype(float).rolling(10).mean()
            ts = pd.to_datetime(b["timestamp"])
            f["wd"] = ts.dt.weekday.values
            f["year"] = ts.dt.year.values
            f["reg"] = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            f["grid"] = (np.arange(len(b)) % H == 0)
            f["ts"] = ts.dt.floor("D").values
            f["fc"] = b["forecast"].values
            f["alloc"] = b["postRebalance_current_allocation"].values
            rows.append(f)
    df = pd.concat(rows, ignore_index=True)
    g = df[df.reg & df.grid].dropna(subset=["fwd"])
    out["overview"] = pd.Series({"n_cases": len(g), "mean_fwd": g.fwd.mean(),
                                 "t_fwd": stats.ttest_1samp(g.fwd, 0).statistic,
                                 "n_days": g.ts.nunique()})
    feats = ["s14", "s5", "s30", "r1", "d14h", "d14l", "d60h", "vratio", "clv", "range_z", "volz", "ma50", "upshare10"]
    res = {}
    for ft in feats:
        try:
            x = g[[ft, "fwd", "fwdz", "ts"]].replace([np.inf, -np.inf], np.nan).dropna()
            xs = (x[ft] - x[ft].mean()) / x[ft].std()
            y = x.fwdz - x.fwdz.mean()
            beta = np.sum(xs * y) / np.sum(xs ** 2)
            e = y - beta * xs
            sc = (xs * e).groupby(x.ts).sum()
            se = np.sqrt(np.sum(sc ** 2)) / np.sum(xs ** 2)
            q = pd.qcut(x[ft], 5, labels=False, duplicates="drop")
            qm = x.groupby(q).fwd.mean()
            res[ft] = {"n": len(x), "slope_z_per_sd": beta, "t_day": beta / se,
                       "q1": qm.iloc[0], "q2": qm.iloc[1], "q3": qm.iloc[2], "q4": qm.iloc[3], "q5": qm.iloc[-1]}
        except Exception as ex:
            res[ft] = {"n": -1}
    out["features_vs_fwd5_regime"] = pd.DataFrame(res).T
    out["by_coin"] = g.groupby("coin").fwd.agg(["count", "mean"])
    out["by_window"] = g.groupby("win").fwd.agg(["count", "mean"])
    out["by_year"] = g.groupby("year").fwd.agg(["count", "mean"])
    # daily next-day return by weekday in regime (all days)
    ga = df[df.reg].dropna(subset=["fwd1"])
    wk = ga.groupby("wd").fwd1.agg(["count", "mean", "std"])
    wk["t"] = wk["mean"] / (wk["std"] / np.sqrt(wk["count"]))
    out["regime_next_day_by_weekday"] = wk
    # forecast buckets: active (fc<0) vs flat
    g2 = g.copy(); g2["active"] = g2.fc < 0
    out["fwd_by_active"] = g2.groupby("active").fwd.agg(["count", "mean", "std"])
    # trades
    try:
        tr = []
        for coin, wins in data["trades"].items():
            for w, t in wins.items():
                if len(t): tr.append(t.assign(coin=coin))
        tr = pd.concat(tr)
        tr["dur_d"] = tr.duration_minutes / 1440
        out["trades_summary"] = tr.groupby("coin").agg(n=("profit_loss_percent", "size"),
            mean_pl=("profit_loss_percent", "mean"), mean_net=("net_profit_loss_percent", "mean"),
            win=("profit_loss_percent", lambda s: (s > 0).mean()), dur=("dur_d", "mean"))
    except Exception as ex:
        out["trades_err"] = str(ex)[:100]
    # book days: largest gains and losses, what preceded them (s14, d14h at prior close)
    try:
        dd = []
        for coin, wins in data["days"].items():
            for w, d in wins.items():
                dd.append(d.assign(coin=coin, win=w))
        dd = pd.concat(dd)
        out["book_days_by_window"] = dd.groupby("win").book_return.agg(["count", "mean", "sum"])
    except Exception as ex:
        out["days_err"] = str(ex)[:100]
    return out
