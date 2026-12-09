def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"]
            df = pd.DataFrame({
                "coin": coin, "win": w,
                "pos": b["postRebalance_current_allocation"].fillna(0),
                "ret": c.shift(-1) / c - 1,
                "fc": b["forecast"].fillna(0),
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
            })
            df["r28"] = c / c.shift(28) - 1
            df["r14"] = c / c.shift(14) - 1
            df["eff"] = (c - c.shift(28)).abs() / c.diff().abs().rolling(28).sum()
            lr = np.log(c).diff()
            df["vol28"] = lr.rolling(28).std() * np.sqrt(28)
            df["z28"] = np.log(c / c.shift(28)) / df["vol28"]
            for h in (7, 14, 28):
                df[f"f{h}"] = c.shift(-h) / c - 1
            df["i"] = np.arange(len(df))
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    mu = d.groupby("coin")["ret"].mean()
    d["gain"] = d["pos"] * d["ret"]
    d["timing"] = d["gain"] - d["pos"] * d["coin"].map(mu)
    a = d[(d.agit == "agitated") & d.ret.notna()]
    out = {}

    def summ(g):
        return pd.Series({"n": len(g), "inpos": (g.pos != 0).mean(),
                          "gain_bps": g.gain.mean() * 1e4, "sum_gain": g.gain.sum(),
                          "timing_bps": g.timing.mean() * 1e4,
                          "coin_ret_bps": g.ret.mean() * 1e4})
    out["by_year"] = a.groupby("year").apply(summ)

    top = a.sort_values("gain", ascending=False).head(30)
    out["top30_by_coin_year"] = top.groupby(["coin", "year"]).gain.agg(["count", "sum"])
    out["gain_without_top30_bps"] = float(a.drop(top.index).gain.mean() * 1e4)

    def clslope(g, x, y):
        g = g[[x, y, "day"]].dropna()
        if len(g) < 20:
            return (np.nan, np.nan, len(g))
        X = np.column_stack([np.ones(len(g)), g[x].values])
        beta, *_ = np.linalg.lstsq(X, g[y].values, rcond=None)
        e = g[y].values - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        S = np.zeros((2, 2))
        for _, idx in g.groupby("day").indices.items():
            s = X[idx].T @ e[idx]
            S += np.outer(s, s)
        G = g.day.nunique()
        V = XtXi @ S @ XtXi * G / (G - 1)
        return (beta[1], beta[1] / np.sqrt(V[1, 1]), len(g))

    res = []
    for reg in ("agitated", "calm"):
        for h in (7, 14, 28):
            g = d[(d.agit == reg) & (d.i % h == 0) & d[f"f{h}"].notna()].copy()
            mh = d[(d.i % h == 0) & d[f"f{h}"].notna()].groupby("coin")[f"f{h}"].mean()
            g["ex"] = g[f"f{h}"] - g.coin.map(mh)
            for x in ("r28", "z28", "r14"):
                b_, t_, n_ = clslope(g, x, "ex")
                res.append({"reg": reg, "h": h, "x": x, "slope": b_, "t": t_, "n": n_})
            up = g[g.r28 > 0]
            b_, t_, n_ = clslope(up, "eff", "ex")
            res.append({"reg": reg, "h": h, "x": "eff|up", "slope": b_, "t": t_, "n": n_})
            dn = g[g.r28 < 0]
            b_, t_, n_ = clslope(dn, "r28", "ex")
            res.append({"reg": reg, "h": h, "x": "r28|down", "slope": b_, "t": t_, "n": n_})
    out["slopes"] = pd.DataFrame(res)

    g = d[(d.agit == "agitated") & (d.i % 14 == 0) & d.f14.notna()].copy()
    m14 = d[(d.i % 14 == 0) & d.f14.notna()].groupby("coin").f14.mean()
    g["ex"] = g.f14 - g.coin.map(m14)
    g["half"] = np.where(g.year <= 2019, "to2019", "from2020")
    g["r28q"] = pd.qcut(g.r28, 3, labels=False)
    out["agit14_r28terc_by_half"] = g.groupby(["half", "r28q"]).ex.agg(["count", "mean"])
    g["volq"] = pd.qcut(g.vol28, 3, labels=False)
    out["agit14_r28terc_by_volterc"] = g.groupby(["volq", "r28q"]).ex.agg(["count", "mean"])
    return out
