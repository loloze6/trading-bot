def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    feats = ["z1", "z3", "z5", "z10", "pos20", "pos60", "clv", "uppershadow", "vsurge", "volratio", "gap_hi20"]
    allres = []
    for H in [3, 5, 10]:
        rows = []
        for coin, wins in data["bars"].items():
            per = []; allret = []
            for w, b in wins.items():
                b = b.reset_index(drop=True).copy()
                c = b["close"].astype(float); r = c.pct_change()
                sd = r.rolling(20).std()
                b["fwd"] = c.shift(-H) / c - 1
                b["z1"] = r / sd
                b["z3"] = (c / c.shift(3) - 1) / (sd * np.sqrt(3))
                b["z5"] = (c / c.shift(5) - 1) / (sd * np.sqrt(5))
                b["z10"] = (c / c.shift(10) - 1) / (sd * np.sqrt(10))
                hi20 = c.rolling(20).max(); lo20 = c.rolling(20).min()
                b["pos20"] = (c - lo20) / (hi20 - lo20)
                hi60 = c.rolling(60).max(); lo60 = c.rolling(60).min()
                b["pos60"] = (c - lo60) / (hi60 - lo60)
                rng = (b["high"] - b["low"]).astype(float).replace(0, np.nan)
                b["clv"] = (c - b["low"]) / rng
                b["uppershadow"] = (b["high"] - np.maximum(b["open"], c)) / rng
                v = b["volume"].astype(float)
                b["vsurge"] = np.log(v.rolling(5).mean() / v.rolling(60).mean())
                b["volratio"] = r.rolling(10).std() / r.rolling(60).std()
                b["gap_hi20"] = (c / hi20 - 1) / sd
                g = b.iloc[::H].copy(); g["coin"] = coin; g["win"] = w
                allret.append(g["fwd"].dropna()); per.append(g)
            m = pd.concat(allret).mean()
            for g in per:
                g["ex"] = g["fwd"] - m; rows.append(g)
        G = pd.concat(rows)
        CA = G[(G["regime_trend"] == "choppy") & (G["regime_agitation"] == "agitated")].dropna(subset=["ex"])
        for ft in feats:
            d = CA.dropna(subset=[ft])
            if len(d) < 20: continue
            sl = stats.linregress(d[ft], d["ex"])
            q = pd.qcut(d[ft], 3, labels=False, duplicates="drop")
            mm = d.groupby(q)["ex"].mean()
            allres.append([H, ft, len(d), round(sl.slope / sl.stderr, 2), round(mm.iloc[0], 4), round(mm.iloc[-1], 4)])
        if H == 5:
            out["CA H5 mean ex, t, n"] = f"{CA['ex'].mean():.4f}, {stats.ttest_1samp(CA['ex'], 0).statistic:.2f}, {len(CA)}"
            out["CA H5 by year"] = CA.assign(y=pd.to_datetime(CA["timestamp"]).dt.year).groupby("y")["ex"].agg(["count", "mean"])
    out["CA slope t by horizon"] = pd.DataFrame(allres, columns=["H", "feat", "n", "t", "lowT", "highT"])
    # book: trades
    T = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            if len(t): T.append(t.assign(coin=coin))
    T = pd.concat(T)
    out["trades n, mean net, share win"] = f"{len(T)}, {T['net_profit_loss_percent'].mean():.3f}, {(T['net_profit_loss_percent']>0).mean():.2f}"
    T["absf"] = T["entry_forecast"].abs()
    q = pd.qcut(T["absf"], 3, labels=False, duplicates="drop")
    out["trades by entry forecast tercile"] = T.groupby(q)["net_profit_loss_percent"].agg(["count", "mean"])
    return out
