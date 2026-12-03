def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    H = [5, 10, 15]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); hi = b["high"].astype(float); lo = b["low"].astype(float); o = b["open"].astype(float)
            r1 = c.pct_change()
            mad = r1.abs().rolling(90, min_periods=40).mean()
            f = pd.DataFrame(index=range(len(b)))
            f["coin"] = coin; f["win"] = w
            f["pos"] = np.arange(len(b))
            f["rt"] = b["regime_trend"].values; f["ra"] = b["regime_agitation"].values
            f["day_sc"] = (r1 / mad).values
            rng = (hi - lo).replace(0, np.nan)
            f["clv"] = ((c - lo) / rng).values
            f["width_sc"] = ((hi - lo) / c.shift(1) / mad).values
            r10 = c / c.shift(10) - 1
            f["r10_sc"] = (r10 / r10.abs().rolling(90, min_periods=40).mean()).values
            f["r30"] = (c / c.shift(30) - 1).values
            f["dd20"] = (c / c.rolling(20).max() - 1).values
            f["dd60"] = (c / c.rolling(60).max() - 1).values
            f["volratio"] = (r1.abs().rolling(10).mean() / mad).values
            f["vlm"] = (b["volume"] / b["volume"].rolling(30).mean()).values
            f["upwick"] = ((hi - np.maximum(o, c)) / c.shift(1) / mad).values
            f["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday.values
            f["alloc"] = b["postRebalance_current_allocation"].values
            for h in [1] + H:
                f[f"fwd{h}"] = (c.shift(-h) / c - 1).values
            rows.append(f)
    df = pd.concat(rows, ignore_index=True)
    for h in [1] + H:
        g = df[df.pos % h == 0]
        drift = g.groupby("coin")[f"fwd{h}"].mean()
        df[f"u{h}"] = df[f"fwd{h}"] - df.coin.map(drift)
    rc = df[(df.rt == "rising") & (df.ra == "calm")]
    out["rising calm bars per coin"] = rc.groupby("coin").size()
    feats = ["day_sc", "clv", "width_sc", "r10_sc", "r30", "dd20", "dd60", "volratio", "vlm", "upwick"]
    res = []
    for h in H:
        g = rc[rc.pos % h == 0]
        for ft in feats:
            try:
                s = g[[ft, f"u{h}"]].dropna()
                if len(s) < 30: continue
                rho, p = stats.spearmanr(s[ft], s[f"u{h}"])
                q = pd.qcut(s[ft], 5, labels=False, duplicates="drop")
                m = s.groupby(q)[f"u{h}"].mean()
                lo_t = stats.ttest_1samp(s[q == q.min()][f"u{h}"], 0).statistic
                hi_t = stats.ttest_1samp(s[q == q.max()][f"u{h}"], 0).statistic
                res.append([h, ft, len(s), round(rho, 3), round(p, 3), round(m.iloc[0]*100, 2), round(lo_t, 2), round(m.iloc[-1]*100, 2), round(hi_t, 2)])
            except Exception as e:
                pass
    out["RC feature vs unusual fwd (grid)"] = pd.DataFrame(res, columns=["h", "feat", "n", "rho", "p", "Q1mean%", "Q1t", "Q5mean%", "Q5t"])
    # same in rising agitated for comparison (h=10)
    ra_ = df[(df.rt == "rising") & (df.ra == "agitated")]
    res = []
    for ft in feats:
        s = ra_[ra_.pos % 10 == 0][[ft, "u10"]].dropna()
        if len(s) < 30: continue
        rho, p = stats.spearmanr(s[ft], s["u10"])
        res.append([ft, len(s), round(rho, 3), round(p, 3)])
    out["rising agitated feature vs u10"] = pd.DataFrame(res, columns=["feat", "n", "rho", "p"])
    # brief shock
    for h in [5, 10, 15]:
        g = rc[rc.pos % h == 0].dropna(subset=["day_sc", "clv", f"u{h}"])
        sh = (-g.day_sc).clip(lower=0) * (1 - g.clv)
        rho, p = stats.spearmanr(sh, g[f"u{h}"])
        sel = g[(g.day_sc < -1.5) & (g.clv < 0.3)]
        out[f"brief shock vs u{h}: rho,p,n; strong n,mean%"] = f"{rho:.3f}, {p:.3f}, {len(g)}; {len(sel)}, {sel[f'u{h}'].mean()*100:.2f}"
    # weekday, 1-day, all RC bars (non-overlapping by construction)
    s = rc.dropna(subset=["u1"])
    out["RC weekday u1 (bps), t, n"] = s.groupby("wd").u1.agg(lambda x: round(x.mean()*1e4, 1)).to_frame("mean").join(
        s.groupby("wd").u1.agg(lambda x: round(stats.ttest_1samp(x, 0).statistic, 2)).rename("t")).join(s.groupby("wd").size().rename("n"))
    # after large up days / down days in RC, 1-day and 5-day
    s = rc.dropna(subset=["day_sc", "u1", "u5"])
    q = pd.qcut(s.day_sc, 10, labels=False, duplicates="drop")
    out["RC day_sc decile -> u1, u5 (%)"] = s.groupby(q).agg(n=("u1", "size"), d=("day_sc", "mean"), u1=("u1", lambda x: round(x.mean()*100, 3)), u5=("u5", lambda x: round(x.mean()*100, 3)))
    # book
    d = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            x = x.copy(); x["coin"] = coin; x["win"] = w; d.append(x)
    D = pd.concat(d)
    out["book daily return by coin (bps), n"] = D.groupby("coin").book_return.agg(lambda s: round(s.mean()*1e4, 2)).to_frame("bps").join(D.groupby("coin").size().rename("n"))
    out["book daily by window (bps)"] = D.groupby("win").book_return.agg(lambda s: round(s.mean()*1e4, 2))
    T = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            if len(t):
                t = t.copy(); t["coin"] = coin; T.append(t)
    if T:
        T = pd.concat(T)
        out["trades by coin"] = T.groupby("coin").net_profit_loss_percent.agg(["count", "mean", "median"])
        out["trades by side"] = T.groupby("side").net_profit_loss_percent.agg(["count", "mean", "median"])
        try:
            out["trades entry_forecast bins"] = T.groupby(pd.qcut(T.entry_forecast, 3, duplicates="drop")).net_profit_loss_percent.agg(["count", "mean"])
        except Exception:
            pass
    return out
