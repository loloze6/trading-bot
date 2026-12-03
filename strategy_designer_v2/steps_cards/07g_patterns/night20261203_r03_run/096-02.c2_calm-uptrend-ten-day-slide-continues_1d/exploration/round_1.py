def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    H = [5, 10, 15]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; o = b["open"]; hi = b["high"]; lo = b["low"]
            r1 = c.pct_change()
            mad = r1.abs().rolling(90, min_periods=40).mean()
            f = pd.DataFrame({"coin": coin, "win": w})
            f["pos"] = np.arange(len(b))
            f["rt"] = b["regime_trend"].values; f["ra"] = b["regime_agitation"].values
            f["day_sc"] = (r1 / mad).values
            rng = (hi - lo).replace(0, np.nan)
            f["clv"] = ((c - lo) / rng).values
            f["width_sc"] = ((hi - lo) / c.shift(1) / mad).values
            r10 = c / c.shift(10) - 1
            f["r10_sc"] = (r10 / (r10.abs().rolling(90, min_periods=40).mean())).values
            f["r30"] = (c / c.shift(30) - 1).values
            f["dd20"] = (c / c.rolling(20).max() - 1).values
            f["dd60"] = (c / c.rolling(60).max() - 1).values
            f["volratio"] = (r1.abs().rolling(10).mean() / mad).values
            f["vlm"] = (b["volume"] / b["volume"].rolling(30).mean()).values
            f["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday.values
            f["alloc"] = b["postRebalance_current_allocation"].values
            for h in H:
                f[f"fwd{h}"] = (c.shift(-h) / c - 1).values
            rows.append(f)
    df = pd.concat(rows, ignore_index=True)
    out = {}
    # drift per coin, horizon: grid over all windows
    for h in H:
        g = df[(df.pos % h == 0)]
        drift = g.groupby("coin")[f"fwd{h}"].mean()
        df[f"u{h}"] = df[f"fwd{h}"] - df.coin.map(drift)
    rc = df[(df.rt == "rising") & (df.ra == "calm")]
    out["rising calm bars per coin"] = rc.groupby("coin").size()
    feats = ["day_sc", "clv", "width_sc", "r10_sc", "r30", "dd20", "dd60", "volratio", "vlm"]
    res = []
    for h in H:
        g = rc[rc.pos % h == 0]
        for ft in feats:
            s = g[[ft, f"u{h}"]].dropna()
            if len(s) < 30: continue
            rho, p = stats.spearmanr(s[ft], s[f"u{h}"])
            q = pd.qcut(s[ft], 5, labels=False, duplicates="drop")
            m = s.groupby(q)[f"u{h}"].mean()
            lo_t = stats.ttest_1samp(s[q == q.min()][f"u{h}"], 0).statistic
            hi_t = stats.ttest_1samp(s[q == q.max()][f"u{h}"], 0).statistic
            res.append([h, ft, len(s), round(rho, 3), round(p, 3), round(m.iloc[0]*100, 2), round(lo_t, 2), round(m.iloc[-1]*100, 2), round(hi_t, 2)])
    out["rising calm feature vs unusual fwd (grid)"] = pd.DataFrame(res, columns=["h", "feat", "n", "rho", "p", "Q1mean%", "Q1t", "Q5mean%", "Q5t"])
    # weekday on 1-day fwd in rising calm
    df["f1"] = df.groupby(["coin", "win"])["fwd5"].transform(lambda x: x) * 0
    rc2 = rc.copy()
    rc2["n1"] = rc2.groupby(["coin", "win"]).pos.transform(lambda x: x)  # placeholder
    # brief's original: wide down day close near low
    g = rc[rc.pos % 5 == 0].dropna(subset=["day_sc", "clv", "u5"])
    g["shock"] = (-g.day_sc).clip(lower=0) * (1 - g.clv)
    rho, p = stats.spearmanr(g.shock, g.u5)
    out["brief shock score vs u5: rho,p,n"] = f"{rho:.3f}, {p:.3f}, {len(g)}"
    for h in [10, 15]:
        g = rc[rc.pos % h == 0].dropna(subset=["day_sc", "clv", f"u{h}"])
        sh = (-g.day_sc).clip(lower=0) * (1 - g.clv)
        rho, p = stats.spearmanr(sh, g[f"u{h}"])
        out[f"brief shock vs u{h}"] = f"{rho:.3f}, {p:.3f}, {len(g)}"
    # book by regime / position
    d = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            x = x.copy(); x["coin"] = coin; x["win"] = w; d.append(x)
    D = pd.concat(d)
    out["book daily return by coin (bps), n"] = D.groupby("coin").book_return.agg(lambda s: round(s.mean()*1e4, 2)).to_frame().join(D.groupby("coin").size().rename("n"))
    # trades
    T = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            t = t.copy(); t["coin"] = coin; T.append(t)
    if T:
        T = pd.concat(T)
        out["trades by coin"] = T.groupby("coin").net_profit_loss_percent.agg(["count", "mean", "median"])
        out["trades entry_forecast bins"] = T.groupby(pd.qcut(T.entry_forecast, 3, duplicates="drop")).net_profit_loss_percent.agg(["count", "mean"])
    return out
