def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; r = c.pct_change()
            b["r1"] = r
            b["sd20"] = r.rolling(20).std()
            b["sd90"] = r.rolling(90).std()
            b["vr"] = np.log(b["sd20"] / b["sd90"])
            b["z20"] = (c / c.shift(20) - 1) / (b["sd20"] * np.sqrt(20))
            b["vrat"] = np.log(b["volume"] / b["volume"].rolling(20).mean())
            b["dnvol"] = -np.sign(r) * b["vrat"].clip(lower=0)
            b["r60"] = c / c.shift(60) - 1
            b["upst"] = r.gt(0).astype(int).groupby(r.le(0).cumsum()).cumsum()
            b["f10"] = c.shift(-10) / c - 1
            b["g10"] = (np.arange(len(b)) % 10) == 0
            b["ca"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            b["nr"] = r.shift(-1)
            b["pnl"] = b["postRebalance_current_allocation"] * b["nr"]
            b["coin"] = coin; b["win"] = w
            rows.append(b)
    d = pd.concat(rows, ignore_index=True)
    dr = d[d["g10"]].groupby("coin")["f10"].mean()
    d["x10"] = d["f10"] - d["coin"].map(dr)
    ca = d[d["ca"]]
    g = ca[ca["g10"]]
    out = {}
    res = []
    for f in ["vr", "dnvol", "r60", "upst", "z20"]:
        s = g[[f, "x10", "timestamp"]].dropna()
        if len(s) < 20: continue
        rho, p = stats.spearmanr(s[f], s["x10"])
        q = pd.qcut(s[f].rank(method="first"), 2, labels=False)
        lo = s[q == 0]["x10"]; hi = s[q == 1]["x10"]
        res.append({"feat": f, "n": len(s), "rho": round(rho, 3), "p": round(p, 3),
                    "lo_half": round(lo.mean() * 100, 2), "hi_half": round(hi.mean() * 100, 2),
                    "t": round(stats.ttest_ind(hi, lo, equal_var=False).statistic, 2)})
    out["ca 10d features (halves)"] = pd.DataFrame(res)
    # book: days in position, pnl by sign of the day's coin move before
    pos = ca[ca["postRebalance_current_allocation"] < 0]
    out["book short days"] = pd.Series({"n": len(pos), "mean_pnl_bps": pos["pnl"].mean() * 1e4,
                                        "t": pos["pnl"].mean() / pos["pnl"].std() * np.sqrt(pos["pnl"].count()),
                                        "hit": (pos["pnl"] > 0).mean()})
    # largest losses: context
    p2 = pos.dropna(subset=["pnl"])
    worst = p2.nsmallest(20, "pnl"); best = p2.nlargest(20, "pnl")
    out["worst vs best context"] = pd.DataFrame({
        "worst": worst[["z20", "vr", "vrat", "r1"]].mean(),
        "best": best[["z20", "vr", "vrat", "r1"]].mean(),
        "all": p2[["z20", "vr", "vrat", "r1"]].mean()})
    # trades
    tr = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            if len(t): tr.append(t.assign(coin=coin))
    if tr:
        t = pd.concat(tr, ignore_index=True)
        t["dur_d"] = t["duration_minutes"] / 1440
        out["trades"] = pd.Series({"n": len(t), "mean_net": t["net_profit_loss_percent"].mean(),
                                   "median_dur_d": t["dur_d"].median(),
                                   "hit": (t["net_profit_loss_percent"] > 0).mean()})
        t["fq"] = pd.qcut(t["entry_forecast"].rank(method="first"), 3, labels=False)
        out["trades by entry forecast tercile"] = t.groupby("fq")["net_profit_loss_percent"].agg(["count", "mean"])
    return out
