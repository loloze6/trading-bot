def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [7, 14, 28]
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float).values
            n = len(c)
            dr = np.r_[np.nan, c[1:] / c[:-1] - 1]
            for h in H:
                for i in range(0, n, h):
                    if i + h >= n:
                        continue
                    fwd = c[i + h] / c[i] - 1
                    r28 = c[i] / c[i - 28] - 1 if i >= 28 else np.nan
                    sm = np.nan
                    if i >= 28:
                        d = dr[i - 27:i + 1]
                        loss = -d[d < 0]
                        if loss.sum() > 0:
                            ls = np.sort(loss)[::-1]
                            sm = 1 - ls[:3].sum() / ls.sum()
                    r7 = c[i] / c[i - 7] - 1 if i >= 7 else np.nan
                    rows.append(dict(coin=coin, w=w, h=h, day=str(b["timestamp"].iloc[i])[:10],
                                     year=str(b["timestamp"].iloc[i])[:4], fwd=fwd, r28=r28, r7=r7, sm=sm,
                                     fc=b["forecast"].iloc[i], tr=b["regime_trend"].iloc[i],
                                     ag=b["regime_agitation"].iloc[i]))
    df = pd.DataFrame(rows)
    df["ex"] = df["fwd"] - df.groupby(["coin", "h"])["fwd"].transform("mean")
    out = {}

    def ct(s, days):
        g = s.groupby(days).sum()
        nd = len(g)
        n = s.notna().sum()
        if nd < 3:
            return pd.Series({"mean": s.mean(), "t": np.nan, "n": n, "days": nd})
        se = np.sqrt(((g - s.mean() * s.groupby(days).count()) ** 2).sum()) / n
        return pd.Series({"mean": s.mean(), "t": s.mean() / se if se > 0 else np.nan, "n": n, "days": nd})

    d = df.dropna(subset=["r28"]).copy()
    d["q"] = d.groupby("h")["r28"].transform(lambda x: pd.qcut(x, 5, labels=False))
    res = []
    for (h, q), g in d.groupby(["h", "q"]):
        s = ct(g["ex"], g["day"])
        s["h"] = h; s["q"] = q; s["r28_mean"] = g["r28"].mean()
        res.append(s)
    out["ex by r28 quintile and horizon"] = pd.DataFrame(res)

    f = d[d["r28"] < 0].copy()
    res = []
    for h, g in f.groupby("h"):
        med = g["sm"].median()
        for lab, gg in [("smooth", g[g.sm >= med]), ("jumpy", g[g.sm < med])]:
            s = ct(gg["ex"], gg["day"]); s["h"] = h; s["grp"] = lab
            res.append(s)
        rho = stats.spearmanr(g["r28"], g["ex"])
        res.append(pd.Series({"h": h, "grp": "spearman r28 vs ex (falls)", "mean": rho[0], "t": np.nan, "n": len(g)}))
    out["falls: smooth vs jumpy"] = pd.DataFrame(res)

    u = d[d["r28"] > 0].copy()
    res = []
    for h, g in u.groupby("h"):
        rho = stats.spearmanr(g["r28"], g["ex"])
        res.append(pd.Series({"h": h, "spearman": rho[0], "n": len(g)}))
    out["rises: r28 vs ex spearman"] = pd.DataFrame(res)

    g28 = f[f.h == 28].copy()
    g28["deep"] = g28["r28"] < g28["r28"].median()
    res = []
    for key in ["tr", "ag", "year", "deep"]:
        for k, gg in g28.groupby(key):
            s = ct(gg["ex"], gg["day"]); s["by"] = key; s["k"] = k
            res.append(s)
    out["falls h28: ex by regime/year/depth"] = pd.DataFrame(res)

    res = []
    for k, gg in f[f.h == 7].groupby(["tr"]):
        s = ct(gg["ex"], gg["day"]); s["tr"] = k
        res.append(s)
    out["falls h7: ex by trend"] = pd.DataFrame(res)

    res = []
    for k, gg in g28.groupby("coin"):
        s = ct(gg["ex"], gg["day"]); s["coin"] = k
        res.append(s)
    out["falls h28 by coin"] = pd.DataFrame(res)
    return out
