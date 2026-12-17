def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            if len(b) < 30:
                continue
            c = b["close"].astype(float).values
            hi = b["high"].astype(float).values
            lo = b["low"].astype(float).values
            n = len(b)
            fc = b["forecast"].fillna(0).astype(float).values
            dfc = np.r_[0, np.diff(fc)]
            hi20 = pd.Series(hi).rolling(20, min_periods=20).max().shift(1).values
            lo20 = pd.Series(lo).rolling(20, min_periods=20).min().shift(1).values
            r1 = pd.Series(c).pct_change().values
            vol20 = pd.Series(r1).rolling(20, min_periods=15).std().values
            for t in range(0, n - H, H):
                fwd = c[t + H] / c[t] - 1
                past5 = c[t] / c[t - 5] - 1 if t >= 5 else np.nan
                rows.append(dict(coin=coin, w=w, t=t, fwd=fwd, past5=past5,
                                 vol=vol20[t], trend=b["regime_trend"].iloc[t],
                                 agit=b["regime_agitation"].iloc[t],
                                 sig=1 if dfc[t] >= 2 else 0,
                                 nh=(c[t] / hi20[t] - 1) if not np.isnan(hi20[t]) else np.nan,
                                 nl=(c[t] / lo20[t] - 1) if not np.isnan(lo20[t]) else np.nan,
                                 rng=(hi[t] - lo[t]) / c[t],
                                 clpos=(c[t] - lo[t]) / (hi[t] - lo[t]) if hi[t] > lo[t] else np.nan,
                                 wd=pd.Timestamp(b["timestamp"].iloc[t]).weekday(),
                                 yr=pd.Timestamp(b["timestamp"].iloc[t]).year))
    g = pd.DataFrame(rows)
    drift = g.groupby("coin")["fwd"].transform("mean")
    sd = g.groupby("coin")["fwd"].transform("std")
    g["ex"] = g["fwd"] - drift
    g["z"] = g["ex"] / sd
    g["reg"] = g["trend"].astype(str) + "_" + g["agit"].astype(str)

    def summ(df, by):
        a = df.groupby(by)["ex"].agg(["count", "mean", "std"])
        a["t"] = a["mean"] / (a["std"] / np.sqrt(a["count"]))
        return a.round(4)

    out = {}
    out["by regime, all grid"] = summ(g, "reg")
    out["signal cases by regime"] = summ(g[g.sig == 1], "reg")
    out["signal cases by year"] = summ(g[g.sig == 1], "yr")
    # past 5d return quintile within regime: continuation / reversal
    g["p5q"] = g.groupby("reg")["past5"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop"))
    out["regime x past5 quintile mean ex"] = g.pivot_table(index="reg", columns="p5q", values="ex", aggfunc="mean").round(4)
    out["regime x past5 quintile t"] = g.pivot_table(index="reg", columns="p5q", values="ex",
        aggfunc=lambda s: s.mean() / (s.std() / np.sqrt(len(s))) if len(s) > 2 else np.nan).round(2)
    # nearness to 20d low graded
    g["nlq"] = pd.qcut(g["nl"], 5, labels=False, duplicates="drop")
    out["nearness to 20d low quintile x regime t"] = g.pivot_table(index="reg", columns="nlq", values="ex",
        aggfunc=lambda s: s.mean() / (s.std() / np.sqrt(len(s))) if len(s) > 2 else np.nan).round(2)
    g["nhq"] = pd.qcut(g["nh"], 5, labels=False, duplicates="drop")
    out["nearness to 20d high quintile x regime t"] = g.pivot_table(index="reg", columns="nhq", values="ex",
        aggfunc=lambda s: s.mean() / (s.std() / np.sqrt(len(s))) if len(s) > 2 else np.nan).round(2)
    g["vq"] = g.groupby("coin")["vol"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop"))
    out["vol quintile"] = summ(g, "vq")
    g["cq"] = pd.qcut(g["clpos"], 5, labels=False, duplicates="drop")
    out["close position in day's range x regime t"] = g.pivot_table(index="reg", columns="cq", values="ex",
        aggfunc=lambda s: s.mean() / (s.std() / np.sqrt(len(s))) if len(s) > 2 else np.nan).round(2)
    out["weekday"] = summ(g, "wd")
    # correlations of z with features per regime
    cor = {}
    for r, d in g.groupby("reg"):
        cor[r] = {f: stats.spearmanr(d[f], d["z"], nan_policy="omit")[0] for f in ["past5", "nh", "nl", "rng", "clpos", "vol"]}
        cor[r]["n"] = len(d)
    out["spearman features vs fwd z by regime"] = pd.DataFrame(cor).T.round(3)
    # book: days around largest gains/losses
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            dd.append(d.assign(coin=coin, w=w))
    D = pd.concat(dd)
    bk = D.groupby(["w", "day"])[["book_return", "coin_return"]].mean().dropna()
    q = bk["book_return"]
    out["book top/bottom 5% days: coin return mean"] = pd.DataFrame({
        "top": [bk[q >= q.quantile(.95)]["coin_return"].mean(), (q >= q.quantile(.95)).sum()],
        "bottom": [bk[q <= q.quantile(.05)]["coin_return"].mean(), (q <= q.quantile(.05)).sum()]},
        index=["coin ret", "n"]).round(4)
    return out
