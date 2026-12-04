def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 3
    drift = {}
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].values; n = len(c)
            idx = np.arange(0, n - H, H)
            allr.extend((c[idx + H] / c[idx] - 1).tolist())
        drift[coin] = np.mean(allr)
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; h = b["high"].values; l = b["low"].values
            n = len(b)
            ser = pd.Series(c)
            r1 = ser.pct_change().values
            vol20 = pd.Series(r1).rolling(20).std().values
            hi20 = pd.Series(h).rolling(20).max().values
            lo20 = pd.Series(l).rolling(20).min().values
            ts = pd.to_datetime(b["timestamp"])
            ca = ((b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")).values
            for off in range(H):
                idx = np.arange(off, n - H, H)
                for i in idx:
                    if not ca[i] or np.isnan(r1[i]): continue
                    rows.append(dict(coin=coin, win=w, off=off, day=str(ts.iloc[i].date()), year=ts.iloc[i].year,
                                     r1=r1[i], z1=r1[i] / vol20[i] if vol20[i] else np.nan,
                                     pos20=(c[i] - lo20[i]) / (hi20[i] - lo20[i]) if hi20[i] > lo20[i] else np.nan,
                                     ex=c[i + H] / c[i] - 1 - drift[coin],
                                     ex1=c[i + 1] / c[i] - 1 - drift[coin] / 3))
    df = pd.DataFrame(rows)

    def clslope(d, x, y="ex"):
        d = d.dropna(subset=[x, y])
        if len(d) < 30: return [np.nan, np.nan, len(d)]
        X = d[x].values - d[x].mean(); Y = d[y].values
        bb = (X * (Y - Y.mean())).sum() / (X ** 2).sum()
        e = Y - Y.mean() - bb * X
        g = pd.DataFrame({"s": X * e, "d": d["day"].values}).groupby("d")["s"].sum()
        se = np.sqrt((g ** 2).sum()) / (X ** 2).sum()
        return [round(bb, 4), round(bb / se, 2), len(d)]
    out = {}
    dn = df[df.r1 < 0].copy()
    res = {}
    for off in range(H):
        d = dn[dn.off == off]
        res[f"off{off}_r1"] = clslope(d, "r1")
        res[f"off{off}_z1"] = clslope(d, "z1")
        d2 = d.copy(); d2["r1w"] = d2.r1.clip(d2.r1.quantile(0.05), None)
        res[f"off{off}_r1_wins"] = clslope(d2, "r1w")
        res[f"off{off}_r1_rank"] = clslope(d2.assign(rk=d2.r1.rank(pct=True)), "rk")
        res[f"off{off}_r1_h1"] = clslope(d, "r1", "ex1")
    out["down_slopes_by_offset"] = pd.DataFrame(res, index=["b", "t", "n"]).T
    d0 = dn[dn.off == 0]
    out["grid0_down_r1_quint"] = d0.groupby(pd.qcut(d0.r1, 4, labels=False))["ex"].agg(["mean", "count", lambda s: s.mean() / s.std() * np.sqrt(len(s))]).round(4)
    dall = dn
    out["alloff_down_z1_quint"] = dall.groupby(pd.qcut(dall.z1, 5, labels=False))["ex"].agg(["mean", "count"]).round(4)
    out["grid0_down_by_year"] = pd.DataFrame({y: clslope(g, "r1") for y, g in d0.groupby("year")}, index=["b", "t", "n"]).T
    out["alldown_by_coin"] = pd.DataFrame({c: clslope(g, "r1") for c, g in dn.groupby("coin")}, index=["b", "t", "n"]).T
    out["alldown_by_window"] = pd.DataFrame({w: clslope(g, "r1") for w, g in dn.groupby("win")}, index=["b", "t", "n"]).T
    out["grid0_down_r1_plus_pos20"] = str(np.round(np.linalg.lstsq(np.c_[np.ones(len(d0.dropna())), d0.dropna()[["r1", "pos20"]].values], d0.dropna().ex.values, rcond=None)[0], 4))
    up = df[(df.r1 > 0) & (df.off == 0)]
    out["grid0_up_r1"] = str(clslope(up, "r1"))
    return out
