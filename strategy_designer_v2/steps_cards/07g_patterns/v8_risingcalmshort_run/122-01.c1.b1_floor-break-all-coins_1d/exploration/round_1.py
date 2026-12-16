def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    H = [5, 10, 20]
    rows = []
    drifts = {}
    for coin, wins in data["bars"].items():
        # coin drift per horizon over all windows, non-overlapping
        for h in H:
            rr = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rr += list(c[idx + h] / c[idx] - 1)
            drifts[(coin, h)] = np.mean(rr) if rr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; lo = b["low"]; hi = b["high"]
            r1 = c.pct_change()
            f = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                "brk_depth": c / lo.shift(1).rolling(20).min() - 1,
                "ret1": r1, "ret5": c / c.shift(5) - 1, "ret20": c / c.shift(20) - 1,
                "dist_hi60": c / hi.rolling(60).max() - 1,
                "volratio": r1.rolling(10).std() / r1.rolling(60).std(),
                "range_rel": ((hi - lo) / c) / ((hi - lo) / c).rolling(20).mean(),
                "clv": (c - lo) / (hi - lo),
                "volu_rel": b["volume"] / b["volume"].rolling(20).mean(),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "alloc": b["postRebalance_current_allocation"],
            })
            for h in H:
                fr = c.shift(-h) / c - 1
                f[f"x{h}"] = -(fr - drifts[(coin, h)])  # short-signed excess
                f[f"g{h}"] = (f["pos"] % h == 0) & fr.notna()
            rows.append(f)
    df = pd.concat(rows, ignore_index=True)
    rc = df[df.rc]
    out["rc share of bars"] = float(df.rc.mean())
    out["rc bars by coin"] = rc.groupby("coin").size()

    def tday(s, days):
        d = pd.Series(s.values).groupby(days.values).sum()
        n = len(d)
        return s.mean() / (np.sqrt((d ** 2).sum()) / len(s)) if len(s) > 1 else np.nan, n

    # baseline short excess in rc
    base = []
    for h in H:
        g = rc[rc[f"g{h}"]]
        t, nd = tday(g[f"x{h}"], g["day"])
        base.append({"h": h, "n": len(g), "days": nd, "mean_short_excess": g[f"x{h}"].mean(), "t": t})
    out["rc baseline short excess"] = pd.DataFrame(base)

    feats = ["brk_depth", "ret1", "ret5", "ret20", "dist_hi60", "volratio", "range_rel", "clv", "volu_rel"]
    cor = []
    for h in H:
        g = rc[rc[f"g{h}"]]
        for ft in feats:
            s = g[[ft, f"x{h}"]].dropna()
            if len(s) > 10:
                r, p = stats.spearmanr(s[ft], s[f"x{h}"])
                cor.append({"h": h, "feat": ft, "n": len(s), "spearman": r, "p": p})
    out["rc feature spearman vs short excess"] = pd.DataFrame(cor)

    # quintiles for h=10
    q = []
    g = rc[rc["g10"]]
    for ft in feats:
        s = g[[ft, "x10", "day"]].dropna()
        if len(s) < 25: continue
        s = s.assign(qq=pd.qcut(s[ft].rank(method="first"), 5, labels=False))
        for k, gg in s.groupby("qq"):
            q.append({"feat": ft, "q": k, "n": len(gg), "feat_mean": gg[ft].mean(), "x10": gg["x10"].mean()})
    out["rc quintiles h10 short excess"] = pd.DataFrame(q)

    # weekday on all rc bars, 1-day short excess (non-overlapping trivially)
    rc2 = rc.copy()
    rc2["nxt"] = np.nan
    out["rc weekday next-day return (x5 grid h1 proxy)"] = rc.groupby("wd")["x5"].agg(["count", "mean"])

    # trades
    tr = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            if len(t): tr.append(t.assign(coin=coin, win=w))
    if tr:
        T = pd.concat(tr)
        out["trades summary"] = T.groupby("side")["net_profit_loss_percent"].agg(["count", "mean", "median", "std"])
        out["trades by coin"] = T.groupby("coin")["net_profit_loss_percent"].agg(["count", "mean"])
        out["trades by window"] = T.groupby("win")["net_profit_loss_percent"].agg(["count", "mean"])
    return out
