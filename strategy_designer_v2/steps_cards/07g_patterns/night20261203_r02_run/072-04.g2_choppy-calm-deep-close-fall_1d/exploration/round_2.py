def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    stat = {}
    for coin, wins in data["bars"].items():
        for H in (1, 2, 3):
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - H, H):
                    rs.append(c[i + H] / c[i] - 1)
            stat[(coin, H)] = (np.mean(rs), np.std(rs, ddof=1))
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; hi = b["high"]; lo = b["low"]; o = b["open"]
            r1 = c.pct_change(); vol20 = r1.rolling(20).std()
            f = pd.DataFrame({
                "clv": (c - lo) / (hi - lo),
                "ret1": r1 / vol20,
                "ret3": (c / c.shift(3) - 1) / (vol20 * np.sqrt(3)),
                "body": (c - o) / (hi - lo),
                "upwick": (hi - np.maximum(c, o)) / (hi - lo),
            })
            for H in (1, 2, 3):
                f[f"ex{H}"] = c.shift(-H) / c - 1 - stat[(coin, H)][0]
                f[f"g{H}"] = (np.arange(len(b)) % H) == 0
            f["sd1"] = stat[(coin, 1)][1]
            f["coin"] = coin; f["win"] = w
            f["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            f["cc"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            f["ch"] = (b["regime_trend"] == "choppy")
            rows.append(f)
    d = pd.concat(rows, ignore_index=True).replace([np.inf, -np.inf], np.nan)

    def clus(x, y, day):
        df = pd.DataFrame({"x": x, "y": y, "day": day}).dropna()
        if len(df) < 10: return {"slope": np.nan, "t": np.nan, "n": len(df), "days": 0}
        X = np.column_stack([np.ones(len(df)), df.x.values])
        beta, *_ = np.linalg.lstsq(X, df.y.values, rcond=None)
        e = df.y.values - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        S = pd.DataFrame(X * e[:, None]).groupby(df.day.values).sum().values
        G = len(S)
        V = XtXi @ (S.T @ S) @ XtXi * G / (G - 1)
        return {"slope": beta[1], "t": beta[1] / np.sqrt(V[1, 1]), "n": len(df), "days": G}

    out = {}
    res = {}
    for H in (1, 2, 3):
        g = d[d.cc & d[f"g{H}"]]
        for col in ["clv", "ret1", "ret3", "body", "upwick"]:
            res[f"{col} H{H}"] = clus(g[col], g[f"ex{H}"], g.day)
        # regime mean with day clustering
        m = g[[f"ex{H}", "day"]].dropna().groupby("day")[f"ex{H}"].sum()
        res[f"mean ex H{H}"] = {"slope": g[f"ex{H}"].mean(), "t": m.mean() / (m.std(ddof=1) / np.sqrt(len(m))) if len(m) > 1 else np.nan, "n": g[f"ex{H}"].notna().sum(), "days": len(m)}
    out["cc: slope of excess on feature (day-clustered)"] = pd.DataFrame(res).T
    # by window consistency for clv and ret3, H1
    g = d[d.cc & d.g1].dropna(subset=["clv", "ex1"])
    bw = g.groupby("win").apply(lambda x: pd.Series({"n": len(x), "rho_clv": stats.spearmanr(x.clv, x.ex1)[0] if len(x) > 5 else np.nan, "rho_ret3": stats.spearmanr(x.ret3, x.ex1, nan_policy="omit")[0] if len(x) > 5 else np.nan, "mean_ex1": x.ex1.mean()}))
    out["cc by window H1"] = bw
    out["clv tercile x H1 cc"] = g.groupby(pd.qcut(g.clv, 3, labels=False)).ex1.agg(["mean", "count"])
    # choppy-agitated and other regimes for comparison: clv H1
    comp = {}
    for name, mask in {"choppy agitated": d.ch & ~d.cc, "not choppy": ~d.ch}.items():
        gg = d[mask & d.g1]
        comp[name] = clus(gg.clv, gg.ex1, gg.day)
    out["clv H1 other regimes"] = pd.DataFrame(comp).T
    return out
