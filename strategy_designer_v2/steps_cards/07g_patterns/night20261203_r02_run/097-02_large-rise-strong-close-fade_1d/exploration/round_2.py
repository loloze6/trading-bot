def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allh = {h: [] for h in (1, 2, 3)}
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"]
            for h in (1, 2, 3):
                g = c.iloc[::h].values
                if len(g) > 1:
                    allh[h] += list(g[1:] / g[:-1] - 1)
            rng = (b["high"] - b["low"])
            mr30 = rng.rolling(30, min_periods=20).mean()
            ts = pd.to_datetime(b["timestamp"])
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "day": ts.dt.floor("D").values,
                "year": ts.dt.year.values,
                "ret1": c.pct_change().values,
                "loc": ((c - b["low"]) / rng.replace(0, np.nan)).values,
                "rise_rng": (c.diff() / mr30).values,
                "upsh": ((b["high"] - np.maximum(b["open"], c)) / rng.replace(0, np.nan)).values,
                "body": ((c - b["open"]) / mr30).values,
                "fc": b["forecast"].values,
                "alloc": b["postRebalance_current_allocation"].values,
                "cc_reg": ((b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")).values,
            })
            for h in (1, 2, 3):
                d[f"f{h}"] = (c.shift(-h) / c - 1).values
            d["g1"] = (c.shift(-1) / c - 1).values
            rows.append(d)
        drift[coin] = {h: np.mean(allh[h]) for h in allh}
    D = pd.concat(rows, ignore_index=True)
    D = D[D.cc_reg].copy()
    for h in (1, 2, 3):
        D[f"u{h}"] = -(D[f"f{h}"] - D.coin.map(lambda k: drift[k][h]))
    def ct(sub, col):
        x = sub[["day", col]].dropna()
        if len(x) < 4: return pd.Series({"n": len(x), "days": x.day.nunique() if len(x) else 0, "mean%": np.nan, "t_day": np.nan})
        s = x.groupby("day")[col].sum() - x.groupby("day")[col].size() * x[col].mean()
        G = len(s); se = np.sqrt((s ** 2).sum() * G / (G - 1)) / len(x)
        return pd.Series({"n": len(x), "days": G, "mean%": 100 * x[col].mean(), "t_day": x[col].mean() / se})
    G2 = D[D.pos % 2 == 0].copy()
    sit = (G2.ret1 > 0) & (G2["loc"] >= 0.75)
    out["h2: situation vs other cc days"] = pd.DataFrame({"sit": ct(G2[sit], "u2"), "other": ct(G2[~sit], "u2"),
        "up other": ct(G2[(~sit) & (G2.ret1 > 0)], "u2"), "down days": ct(G2[G2.ret1 <= 0], "u2")}).round(3)
    a, bq = G2[sit].u2.dropna(), G2[~sit].u2.dropna()
    out["welch sit minus other h2"] = float(stats.ttest_ind(a, bq, equal_var=False).statistic)
    # graded: score = loc * rise_rng among up days
    U = G2[G2.ret1 > 0].copy()
    U["score"] = U["loc"] * U["rise_rng"]
    out["up days h2 by score tercile"] = U.groupby(pd.qcut(U.score, 3, labels=False)).apply(lambda s: ct(s, "u2")).round(3)
    out["up days h2 by loc tercile"] = U.groupby(pd.qcut(U["loc"], 3, labels=False)).apply(lambda s: ct(s, "u2")).round(3)
    out["up days h2 by upper-shadow share tercile"] = U.groupby(pd.qcut(U.upsh, 3, labels=False, duplicates="drop")).apply(lambda s: ct(s, "u2")).round(3)
    out["up days spearman score vs u2"] = pd.Series(stats.spearmanr(U.score, U.u2, nan_policy="omit")[:2], index=["rho", "p"])
    out["up days spearman upsh vs u2"] = pd.Series(stats.spearmanr(U.upsh, U.u2, nan_policy="omit")[:2], index=["rho", "p"])
    out["situation h2 by coin"] = G2[sit].groupby("coin").apply(lambda s: ct(s, "u2")).round(3)
    out["situation h2 by year"] = G2[sit].groupby("year").apply(lambda s: ct(s, "u2")).round(3)
    out["all cc h2 by year"] = G2.groupby("year").apply(lambda s: ct(s, "u2")).round(3)
    out["all cc h2 by coin"] = G2.groupby("coin").apply(lambda s: ct(s, "u2")).round(3)
    # book: what the strategy actually did in explore half
    D["short_on"] = D.alloc < 0
    D["posgain"] = D.alloc * D.g1
    out["book: short bars vs situation bars"] = pd.Series({
        "short bars": int(D.short_on.sum()),
        "short bars mean gain bps": 1e4 * D.loc[D.short_on, "posgain"].mean(),
        "short bars t": D.loc[D.short_on, "posgain"].mean() / (D.loc[D.short_on, "posgain"].std() / np.sqrt(D.short_on.sum())),
        "sit days (all bars)": int(((D.ret1 > 0) & (D["loc"] >= 0.75)).sum()),
        "sit days with fc<0": int(((D.ret1 > 0) & (D["loc"] >= 0.75) & (D.fc < 0)).sum()),
        "fc<0 days": int((D.fc < 0).sum()),
    })
    # all bars (not grid) of situation, h1 and h2, day-clustered
    S = D[(D.ret1 > 0) & (D["loc"] >= 0.75)]
    out["situation all bars h1/h2/h3 (overlapping, info)"] = pd.DataFrame({h: ct(S, f"u{h}") for h in ("u1",) } | {"u2": ct(S, "u2"), "u3": ct(S, "u3")}).round(3) if False else pd.DataFrame({"u1": ct(S, "u1"), "u2": ct(S, "u2"), "u3": ct(S, "u3")}).round(3)
    return out
