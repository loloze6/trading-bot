def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 3
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; h = b["high"]; l = b["low"]
            r1 = c.pct_change()
            std20 = r1.rolling(20).std()
            hh20 = h.rolling(20).max()
            b["depth"] = (c - hh20) / hh20 / std20
            b["ret1"] = r1
            b["ret1z"] = r1 / std20
            b["ret5"] = c.pct_change(5)
            b["ret10"] = c.pct_change(10)
            b["clv"] = (c - l) / (h - l).replace(0, np.nan)
            b["rangez"] = (h - l) / c / std20
            b["vol_ratio"] = std20 / r1.rolling(60).std()
            b["vol20"] = std20
            ll20 = l.rolling(20).min()
            b["pos_range"] = (c - ll20) / (hh20 - ll20).replace(0, np.nan)
            inreg = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            b["inreg"] = inreg
            # run length in regime within window
            grp = (inreg != inreg.shift()).cumsum()
            b["reg_age"] = inreg.groupby(grp).cumsum()
            b["fwd"] = c.shift(-H) / c - 1
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            g = b.iloc[::H].copy()
            g["coin"] = coin; g["window"] = w
            rows.append(g)
    G = pd.concat(rows)
    G = G.dropna(subset=["fwd"])
    drift = G.groupby("coin")["fwd"].mean()
    G["ex"] = G["fwd"] - G["coin"].map(drift)
    R = G[G["inreg"]].copy()
    out = {}
    out["n_inreg_cases"] = len(R)
    out["mean_ex_inreg"] = float(R["ex"].mean())
    out["t_ex_inreg"] = float(stats.ttest_1samp(R["ex"], 0).statistic)
    feats = ["depth", "ret1z", "ret5", "ret10", "clv", "rangez", "vol_ratio", "vol20", "pos_range", "reg_age"]
    corr = []
    for f in feats:
        d = R[[f, "ex"]].dropna()
        sl = stats.linregress(d[f], d["ex"])
        corr.append({"feat": f, "n": len(d), "slope_t": sl.slope / sl.stderr, "r": sl.rvalue})
    out["feature_slopes_inreg"] = pd.DataFrame(corr).round(3)
    qtab = []
    for f in feats:
        d = R[[f, "ex"]].dropna()
        q = pd.qcut(d[f].rank(method="first"), 5, labels=False)
        m = d.groupby(q)["ex"].agg(["mean", "count"])
        row = {"feat": f}
        for k in range(5):
            row[f"q{k+1}"] = round(m.loc[k, "mean"] * 100, 2)
        qtab.append(row)
    out["quintile_ex_pct_inreg"] = pd.DataFrame(qtab)
    out["by_weekday"] = R.groupby("wd")["ex"].agg(["mean", "count"]).round(4)
    out["by_coin"] = R.groupby("coin")["ex"].agg(["mean", "count"]).round(4)
    out["by_window"] = R.groupby("window")["ex"].agg(["mean", "count"]).round(4)
    # book on regime days
    D = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; d["window"] = w
            D.append(d)
    D = pd.concat(D)
    out["book_daily_mean_bps"] = round(D["book_return"].mean() * 1e4, 2)
    return out
