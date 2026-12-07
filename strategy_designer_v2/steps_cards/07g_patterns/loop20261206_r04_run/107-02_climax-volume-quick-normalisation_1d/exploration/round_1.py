def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            for i in range(0, n - H, H):
                allr.append(c[i + H] / c[i] - 1)
        drift[coin] = np.mean(allr) if allr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; v = b["volume"]
            b["vr"] = v / v.shift(1).rolling(20).mean()
            b["r5"] = c / c.shift(5) - 1
            b["r20"] = c / c.shift(20) - 1
            b["r1"] = c / c.shift(1) - 1
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            b["clv"] = (c - b["low"]) / rng
            b["vol20"] = b["r1"].rolling(20).std()
            b["dlow20"] = c / b["low"].rolling(20).min() - 1
            b["dhigh20"] = c / b["high"].rolling(20).max() - 1
            b["vr_max5"] = b["vr"].rolling(5).max()
            b["vtrend"] = np.log(v.rolling(5).mean() / v.shift(5).rolling(15).mean())
            b["fwd"] = c.shift(-H) / c - 1
            b["fa"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            g = b.iloc[0:len(b):H].copy()
            g["coin"] = coin; g["win"] = w
            g["unus"] = g["fwd"] - drift[coin]
            g["fc"] = g["forecast"]
            rows.append(g)
    df = pd.concat(rows)
    df = df[df["fwd"].notna()]
    fa = df[df["fa"]].copy()
    out = {}
    out["counts"] = pd.Series({"all_grid": len(df), "fa_grid": len(fa),
                               "fa_mean_unus": fa["unus"].mean(),
                               "fa_t": stats.ttest_1samp(fa["unus"], 0).statistic,
                               "nonfa_mean_unus": df[~df["fa"]]["unus"].mean()})
    def qtab(col, q=5):
        x = fa[[col, "unus"]].dropna()
        x["q"] = pd.qcut(x[col].rank(method="first"), q, labels=False)
        t = x.groupby("q")["unus"].agg(["count", "mean", "std"])
        t["t"] = t["mean"] / (t["std"] / np.sqrt(t["count"]))
        t["colmean"] = x.groupby("q")[col].mean()
        return t
    for col in ["vr", "r5", "r20", "clv", "vol20", "dlow20", "dhigh20", "vr_max5", "vtrend"]:
        out["q_" + col] = qtab(col)
    sp = {}
    for col in ["vr", "r5", "r20", "clv", "vol20", "dlow20", "dhigh20", "vr_max5", "vtrend"]:
        x = fa[[col, "unus"]].dropna()
        r, p = stats.spearmanr(x[col], x["unus"])
        sp[col] = (r, p, len(x))
    out["spearman_fa"] = pd.DataFrame(sp, index=["rho", "p", "n"]).T
    out["fa_by_coin"] = fa.groupby("coin")["unus"].agg(["count", "mean"])
    out["fa_by_win"] = fa.groupby("win")["unus"].agg(["count", "mean"])
    out["fa_by_weekday"] = fa.groupby("wd")["unus"].agg(["count", "mean"])
    out["fa_by_year"] = fa.groupby("yr")["unus"].agg(["count", "mean"])
    # book daily on fa days
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; dd.append(d)
    dd = pd.concat(dd)
    out["book_days_summary"] = pd.Series({"n": dd["book_return"].notna().sum(),
                                          "mean_book": dd["book_return"].mean(),
                                          "mean_coin": dd["coin_return"].mean()})
    return out
