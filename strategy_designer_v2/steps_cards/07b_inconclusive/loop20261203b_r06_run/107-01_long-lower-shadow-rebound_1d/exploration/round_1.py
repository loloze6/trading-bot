def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [1, 3, 5, 10]
    rows = []
    # coin drift per horizon over all windows (non-overlapping grid)
    drift = {}
    for c, ws in bars.items():
        for h in H:
            rs = []
            for w, b in ws.items():
                cl = b["close"].values
                for i in range(0, len(cl) - h, h):
                    rs.append(cl[i + h] / cl[i] - 1)
            drift[(c, h)] = (np.mean(rs), np.std(rs, ddof=1))
    for c, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            rng = (b["high"] - b["low"]).rolling(20, min_periods=10).mean()
            shadow = (np.minimum(b["open"], b["close"]) - b["low"]) / rng
            body_dn = (b["close"] - b["open"]) / rng
            reg = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            cl = b["close"].values
            ts = pd.to_datetime(b["timestamp"])
            for h in H:
                for i in range(0, len(b) - h, h):
                    if not reg.iloc[i]:
                        continue
                    r = cl[i + h] / cl[i] - 1
                    rows.append(dict(coin=c, win=w, year=ts.iloc[i].year, wd=ts.iloc[i].weekday(),
                                     day=ts.iloc[i].normalize(), h=h, fc=b["forecast"].iloc[i],
                                     sh=shadow.iloc[i], body=body_dn.iloc[i],
                                     ex=r - drift[(c, h)][0], tot=r, z=(r - drift[(c, h)][0]) / drift[(c, h)][1]))
    df = pd.DataFrame(rows).dropna(subset=["sh", "ex"])

    def slope_t(d, x="fc"):
        d = d.dropna(subset=[x])
        if len(d) < 15 or d[x].std() == 0:
            return pd.Series(dict(n=len(d), slope=np.nan, t=np.nan))
        X = np.column_stack([np.ones(len(d)), d[x].values]); y = d["ex"].values
        XtXi = np.linalg.inv(X.T @ X); beta = XtXi @ X.T @ y; e = y - X @ beta
        g = pd.DataFrame(X * e[:, None]).groupby(d["day"].values).sum().values
        G = len(g); V = XtXi @ (g.T @ g) @ XtXi * G / max(G - 1, 1) * (len(d) - 1) / (len(d) - 2)
        return pd.Series(dict(n=len(d), slope=beta[1], t=beta[1] / np.sqrt(V[1, 1])))

    out = {}
    out["by_horizon_fc"] = df.groupby("h").apply(slope_t)
    out["by_horizon_rawshadow"] = df.groupby("h").apply(lambda d: slope_t(d, "sh"))
    d3 = df[df.h == 3].copy()
    out["h3_by_coin"] = d3.groupby("coin").apply(slope_t)
    out["h3_by_year"] = d3.groupby("year").apply(slope_t)
    out["h3_by_window"] = d3.groupby("win").apply(slope_t)
    d3["q"] = pd.qcut(d3["sh"].rank(method="first"), 5, labels=False)
    out["h3_quintile_rawshadow"] = d3.groupby("q").agg(n=("ex", "size"), sh=("sh", "mean"), ex=("ex", "mean"),
                                                       tot=("tot", "mean"), z=("z", "mean"))
    d10 = df[df.h == 10].copy()
    d10["q"] = pd.qcut(d10["sh"].rank(method="first"), 3, labels=False)
    out["h10_tercile_rawshadow"] = d10.groupby("q").agg(n=("ex", "size"), sh=("sh", "mean"), ex=("ex", "mean"), tot=("tot", "mean"))
    d3["up_close"] = d3["body"] > 0
    out["h3_by_closeside"] = d3.groupby("up_close").apply(lambda d: slope_t(d, "sh"))
    out["n_coins_windows"] = str(df.groupby("coin")["win"].nunique().to_dict())
    return out
