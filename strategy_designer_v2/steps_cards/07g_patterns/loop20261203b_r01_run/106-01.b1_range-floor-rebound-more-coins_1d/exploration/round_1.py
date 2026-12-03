def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 3
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; h = b["high"].values; l = b["low"].values; o = b["open"].values
            n = len(b)
            idx = np.arange(0, n - H, H)
            fr = c[idx + H] / c[idx] - 1
            allr.extend(fr.tolist())
            ser = pd.Series(c)
            hi20 = pd.Series(h).rolling(20).max().values
            lo20 = pd.Series(l).rolling(20).min().values
            r1 = ser.pct_change().values
            r5 = ser.pct_change(5).values
            r20 = ser.pct_change(20).values
            vol20 = pd.Series(r1).rolling(20).std().values
            vol60 = pd.Series(r1).rolling(60).std().values
            rng = (h - l) / c
            clv = np.where(h > l, (c - l) / np.where(h > l, h - l, 1), np.nan)
            pos20 = (c - lo20) / (hi20 - lo20)
            ts = pd.to_datetime(b["timestamp"])
            for i, f in zip(idx, fr):
                rows.append(dict(coin=coin, win=w, day=str(ts.iloc[i].date()), wd=ts.iloc[i].dayofweek,
                                 year=ts.iloc[i].year, fwd=f,
                                 ca=(b["regime_trend"].iloc[i] == "choppy") and (b["regime_agitation"].iloc[i] == "agitated"),
                                 r1=r1[i], r5=r5[i], r20=r20[i], volr=vol20[i] / vol60[i] if vol60[i] else np.nan,
                                 vol20=vol20[i], rng=rng[i] / vol20[i] if vol20[i] else np.nan, clv=clv[i], pos20=pos20[i],
                                 gap=o[i] / c[i - 1] - 1 if i > 0 else np.nan,
                                 alloc=b["postRebalance_current_allocation"].iloc[i]))
        drift[coin] = np.mean(allr)
    df = pd.DataFrame(rows)
    df["ex"] = df["fwd"] - df["coin"].map(drift)
    ca = df[df["ca"]].dropna(subset=["r1"]).copy()
    out = {}
    out["n_ca_cases"] = len(ca)
    out["ca_mean_excess_t"] = f"{ca.ex.mean():.4f} t={stats.ttest_1samp(ca.ex,0).statistic:.2f}"

    def clslope(d, x):
        d = d.dropna(subset=[x, "ex"])
        if len(d) < 30: return (np.nan, np.nan, len(d))
        X = d[x].values - d[x].mean(); y = d["ex"].values
        b = (X * (y - y.mean())).sum() / (X ** 2).sum()
        e = y - y.mean() - b * X
        g = pd.DataFrame({"s": X * e, "d": d["day"].values}).groupby("d")["s"].sum()
        se = np.sqrt((g ** 2).sum()) / (X ** 2).sum()
        return (b, b / se, len(d))
    feats = ["r1", "r5", "r20", "volr", "vol20", "rng", "clv", "pos20", "gap"]
    sl = {}
    for f in feats:
        b, t, n = clslope(ca, f); sl[f] = [b, t, n]
        b, t, n = clslope(ca[ca.r1 < 0], f); sl[f] += [b, t, n]
        b, t, n = clslope(ca[ca.r1 > 0], f); sl[f] += [b, t, n]
    out["slopes_all_down_up"] = pd.DataFrame(sl, index=["b_all", "t_all", "n_all", "b_dn", "t_dn", "n_dn", "b_up", "t_up", "n_up"]).T.round(4)
    for f in ["r1", "r5", "r20", "volr", "rng", "clv", "pos20"]:
        q = pd.qcut(ca[f], 5, labels=False, duplicates="drop")
        out["q_" + f] = ca.groupby(q)["ex"].agg(["mean", "count", lambda s: s.mean() / s.std() * np.sqrt(len(s))]).round(4)
    out["by_wd"] = ca.groupby("wd")["ex"].agg(["mean", "count"]).round(4)
    out["by_year"] = ca.groupby("year")["ex"].agg(["mean", "count"]).round(4)
    out["by_coin"] = ca.groupby("coin")["ex"].agg(["mean", "count"]).round(4)
    out["downday_pos_q"] = ca[ca.r1 < 0].groupby(pd.qcut(ca[ca.r1 < 0].pos20, 3, labels=False))["ex"].agg(["mean", "count"]).round(4)
    out["upday_pos_q"] = ca[ca.r1 > 0].groupby(pd.qcut(ca[ca.r1 > 0].pos20, 3, labels=False))["ex"].agg(["mean", "count"]).round(4)
    out["nonCA_mean"] = round(df[~df.ca].ex.mean(), 4)
    return out
