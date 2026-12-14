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
            b["z20"] = (c / c.shift(20) - 1) / (b["sd20"] * np.sqrt(20))
            b["z5"] = (c / c.shift(5) - 1) / (b["sd20"] * np.sqrt(5))
            b["r1z"] = r / b["sd20"]
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            b["clv"] = (b["close"] - b["low"]) / rng
            b["wid"] = rng / c / b["sd20"]
            b["dhi"] = (c / c.rolling(20).max() - 1) / b["sd20"]
            b["dlo"] = (c / c.rolling(20).min() - 1) / b["sd20"]
            b["vrat"] = np.log(b["volume"] / b["volume"].rolling(20).mean())
            b["ma50d"] = (c / c.rolling(50).mean() - 1) / b["sd20"]
            for h in (3, 5, 10):
                b[f"f{h}"] = c.shift(-h) / c - 1
                b[f"g{h}"] = (np.arange(len(b)) % h) == 0
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["ca"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            b["coin"] = coin; b["win"] = w
            rows.append(b)
    d = pd.concat(rows, ignore_index=True)
    out = {}
    # coin drift per horizon (all windows, grid)
    for h in (3, 5, 10):
        dr = d[d[f"g{h}"]].groupby("coin")[f"f{h}"].mean()
        d[f"x{h}"] = d[f"f{h}"] - d["coin"].map(dr)
    ca = d[d["ca"]]
    out["ca coin-days and share"] = pd.Series({"ca_days": len(ca), "share": len(ca) / len(d)})
    feats = ["z20", "z5", "r1z", "clv", "wid", "dhi", "dlo", "vrat", "ma50d"]
    res = []
    for h in (3, 5, 10):
        g = ca[ca[f"g{h}"]]
        for f in feats:
            s = g[[f, f"x{h}"]].dropna()
            if len(s) < 30: continue
            rho, p = stats.spearmanr(s[f], s[f"x{h}"])
            q = pd.qcut(s[f], 3, labels=False, duplicates="drop")
            lo = s[q == 0][f"x{h}"]; hi = s[q == q.max()][f"x{h}"]
            t = stats.ttest_ind(hi, lo, equal_var=False).statistic
            res.append({"h": h, "feat": f, "n": len(s), "rho": round(rho, 3), "p": round(p, 4),
                        "lo_tercile": round(lo.mean() * 100, 2), "hi_tercile": round(hi.mean() * 100, 2), "t_hi_lo": round(t, 2)})
    out["ca features vs excess fwd"] = pd.DataFrame(res)
    g = ca[ca["g5"]]
    out["ca weekday x5"] = g.groupby("wd")["x5"].agg(["count", "mean"])
    out["ca by year x10"] = ca[ca["g10"]].groupby(pd.to_datetime(ca[ca["g10"]]["timestamp"]).dt.year)["x10"].agg(["count", "mean"])
    out["ca by coin x10"] = ca[ca["g10"]].groupby("coin")["x10"].agg(["count", "mean"])
    # book on ca days: position and next-day return
    ca2 = ca.copy()
    ca2["nr"] = ca2.groupby(["coin", "win"])["r1"].shift(-1)
    ca2["pnl"] = ca2["postRebalance_current_allocation"] * ca2["nr"]
    out["book pnl by z20 tercile"] = ca2.groupby(pd.qcut(ca2["z20"], 3, labels=False, duplicates="drop"))["pnl"].agg(["count", "mean"])
    return out
