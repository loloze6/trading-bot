def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    allfwd = {}
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            ret = c.pct_change()
            b["fwd"] = c.shift(-H) / c - 1
            b["dsl"] = c.rolling(30, min_periods=30).apply(lambda x: 29 - int(np.argmin(x)), raw=True)
            b["r1"] = ret
            b["r5"] = c / c.shift(5) - 1
            b["r20"] = c / c.shift(20) - 1
            b["fromlow"] = c / c.rolling(30, min_periods=30).min() - 1
            b["fromhigh"] = c / c.rolling(30, min_periods=30).max() - 1
            b["vol20"] = ret.rolling(20, min_periods=20).std()
            b["vol5_20"] = ret.rolling(5).std() / b["vol20"]
            b["r1z"] = ret / b["vol20"]
            b["r5z"] = b["r5"] / (b["vol20"] * np.sqrt(5))
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            b["cloc"] = (b["close"] - b["low"]) / rng
            b["rngz"] = (rng / c) / b["vol20"]
            b["volu"] = b["volume"] / b["volume"].rolling(20, min_periods=10).mean()
            dn = (ret < 0).astype(int)
            b["downrun"] = dn.groupby((dn == 0).cumsum()).cumsum()
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            g = b.iloc[::H]
            g = g[g["fwd"].notna()]
            allfwd.setdefault(coin, []).extend(g["fwd"].tolist())
            g = g[(g["regime_trend"] == "falling") & (g["regime_agitation"] == "agitated")].copy()
            g["coin"] = coin; g["win"] = w
            rows.append(g)
    df = pd.concat(rows)
    mu = {k: np.mean(v) for k, v in allfwd.items()}
    sd = {k: np.std(v, ddof=1) for k, v in allfwd.items()}
    df["ex"] = df["fwd"] - df["coin"].map(mu)
    df["exz"] = df["ex"] / df["coin"].map(sd)
    out = {"n_regime_samples": len(df), "mean_ex": df["ex"].mean(),
           "t_ex": df["ex"].mean() / (df["ex"].std() / np.sqrt(len(df)))}
    feats = ["dsl", "r1", "r5", "r20", "fromlow", "fromhigh", "vol20", "vol5_20", "r1z", "r5z", "cloc", "rngz", "volu", "downrun"]
    rr = []
    for f in feats:
        d = df[[f, "ex", "exz"]].dropna()
        if len(d) < 30: continue
        rho, p = stats.spearmanr(d[f], d["exz"])
        sl = stats.linregress(d[f], d["exz"])
        q = pd.qcut(d[f].rank(method="first"), 3, labels=False)
        m = d.groupby(q)["ex"].mean()
        top, bot = d["ex"][q == 2], d["ex"][q == 0]
        tw = stats.ttest_ind(top, bot, equal_var=False).statistic
        rr.append([f, len(d), rho, sl.slope / sl.stderr, m.iloc[0], m.iloc[1], m.iloc[2], tw])
    out["features"] = pd.DataFrame(rr, columns=["f", "n", "rho", "slope_t", "ex_lo", "ex_mid", "ex_hi", "welch_hi_lo"]).round(4)
    out["by_coin"] = df.groupby("coin")["ex"].agg(["count", "mean"]).round(4)
    out["by_year"] = df.groupby("yr")["ex"].agg(["count", "mean"]).round(4)
    out["by_weekday"] = df.groupby("wd")["ex"].agg(["count", "mean"]).round(4)
    # book on regime days
    bd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            bb = data["bars"][coin][w]
            d = d.copy(); d["coin"] = coin
            d["trend"] = bb["regime_trend"].values[:len(d)] if len(bb) == len(d) else np.nan
            d["agit"] = bb["regime_agitation"].values[:len(d)] if len(bb) == len(d) else np.nan
            d["prev_in"] = ((d["trend"] == "falling") & (d["agit"] == "agitated")).shift(1)
            bd.append(d)
    bd = pd.concat(bd)
    ib = bd[bd["prev_in"] == True]
    out["book_regime_daily"] = pd.Series({"n": len(ib), "book_mean": ib["book_return"].mean(), "coin_mean": ib["coin_return"].mean(),
                                          "book_t": ib["book_return"].mean() / (ib["book_return"].std() / np.sqrt(len(ib)))}).round(5)
    return out
