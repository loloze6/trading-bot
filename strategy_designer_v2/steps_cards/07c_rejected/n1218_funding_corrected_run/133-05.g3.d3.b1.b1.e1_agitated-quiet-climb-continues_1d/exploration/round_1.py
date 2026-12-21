def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    # coin-level drift and usual move over all windows, non-overlapping grid
    coin_stats = {}
    for coin, wins in data["bars"].items():
        rets = []
        for w, df in wins.items():
            c = df["close"].values
            for i in range(0, len(c) - H, H):
                rets.append(c[i + H] / c[i] - 1)
        coin_stats[coin] = (np.mean(rets), np.std(rets, ddof=1), len(rets))
    for coin, wins in data["bars"].items():
        mu, sd, _ = coin_stats[coin]
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            r1 = c.pct_change()
            r20 = c / c.shift(20) - 1
            s20 = r1.rolling(20).std()
            fwd = c.shift(-H) / c - 1
            z = r1 / s20
            r5p = c / c.shift(5) - 1
            dd = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(df)),
                               "r1": r1, "r20": r20, "z": z, "fwd": fwd, "r5p": r5p,
                               "agit": df["regime_agitation"], "trend": df["regime_trend"],
                               "year": pd.to_datetime(df["timestamp"]).dt.year,
                               "day": pd.to_datetime(df["timestamp"]).dt.floor("D")})
            dd["ex"] = (dd["fwd"] - mu) / sd
            dd["exraw"] = dd["fwd"] - mu
            rows.append(dd)
    A = pd.concat(rows).dropna(subset=["fwd", "z", "r20"])
    G = A[A["pos"] % H == 0]  # grid
    out = {}
    def summ(df, key):
        g = df.groupby(key)["exraw"]
        t = g.mean() / (g.std() / np.sqrt(g.count()))
        return pd.DataFrame({"n": g.count(), "mean_ex_pct": g.mean() * 100, "t": t,
                             "mean_strength": df.groupby(key)["ex"].mean()})
    ag = G[G["agit"] == "agitated"].copy()
    ag["zb"] = pd.cut(ag["z"], [-np.inf, -2, -1, -0.3, 0, 0.3, 1, 2, np.inf])
    ag["r20s"] = np.where(ag["r20"] > 0, "r20up", "r20down")
    out["agitated: by today's move (z) and r20 sign"] = summ(ag, ["r20s", "zb"])
    cal = G[G["agit"] == "calm"].copy()
    cal["zb"] = pd.cut(cal["z"], [-np.inf, -2, -1, -0.3, 0, 0.3, 1, 2, np.inf])
    out["calm: by today's move (z)"] = summ(cal, "zb")
    ag["r20q"] = pd.qcut(ag["r20"], 5)
    out["agitated: by 20d return quintile"] = summ(ag, "r20q")
    ag["r5q"] = pd.qcut(ag["r5p"], 5)
    out["agitated: by past 5d return quintile"] = summ(ag, "r5q")
    sit = ag[(ag["r20"] > 0) & (ag["r1"] > 0)]
    out["situation: by trend"] = summ(sit, "trend")
    out["situation: by coin"] = summ(sit, "coin")
    out["situation: by year"] = summ(sit, "year")
    # correlation z vs ex within situation and in all agitated
    out["situation corr z vs ex (spearman)"] = str(stats.spearmanr(sit["z"], sit["ex"]))
    out["agitated corr z vs ex (spearman)"] = str(stats.spearmanr(ag["z"], ag["ex"]))
    out["agitated corr r20 vs ex"] = str(stats.spearmanr(ag["r20"], ag["ex"]))
    out["agitated corr r5p vs ex"] = str(stats.spearmanr(ag["r5p"], ag["ex"]))
    out["all grid corr r20 vs ex"] = str(stats.spearmanr(G["r20"], G["ex"]))
    out["coin stats"] = pd.DataFrame(coin_stats, index=["mu5", "sd5", "n"]).T
    return out
