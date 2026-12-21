def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    drift = {}
    for coin, wins in data["bars"].items():
        g = []
        for w, b in wins.items():
            c = b["close"].values
            for i in range(0, len(c) - 10, 10):
                g.append(c[i + 10] / c[i] - 1)
        drift[coin] = np.mean(g) if g else np.nan
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r1 = c.pct_change()
            vol = r1.rolling(20).std()
            z = r1 / vol
            d = pd.DataFrame({
                "s2": (c / c.shift(2) - 1) / vol,
                "s5": (c / c.shift(5) - 1) / (vol * np.sqrt(5)),
                "s10": (c / c.shift(10) - 1) / (vol * np.sqrt(10)),
                "minz5": z.rolling(5).min(),
                "fwd10": c.shift(-10) / c - 1,
                "fwd5": c.shift(-5) / c - 1,
                "agit": b["regime_agitation"], "trend": b["regime_trend"],
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "year": pd.to_datetime(b["timestamp"]).dt.year})
            d["coin"] = coin; d["win"] = w
            d["ex10"] = d["fwd10"] - drift[coin]
            d["grid"] = (np.arange(len(d)) % 10 == 0)
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    G = D[D.grid].dropna(subset=["s2", "s5", "s10", "ex10"])

    def summ(E, col="ex10"):
        E = E.dropna(subset=[col])
        if len(E) < 3:
            return pd.Series({"n": len(E)})
        m = E[col].mean()
        s = E.groupby("day")[col].apply(lambda x: (x - m).sum())
        g = len(s)
        se = np.sqrt((s ** 2).sum() * g / max(g - 1, 1)) / len(E)
        return pd.Series({"n": len(E), "days": g, "mean": m, "t": m / se if se > 0 else np.nan})

    out = {}
    for sig in ["s2", "s5", "s10"]:
        res = {}
        for (a, tr), e in G.groupby(["agit", "trend"]):
            if len(e) >= 20:
                rho, p = stats.spearmanr(e[sig], e["ex10"])
                res[(a, tr)] = {"n": len(e), "rho": rho, "p": p}
        out[f"grid spearman {sig} vs ex10 by agit x trend"] = pd.DataFrame(res).T
    C = G[G.agit == "calm"].copy()
    C["q"] = pd.qcut(C["s5"], 4, labels=["q1low", "q2", "q3", "q4high"])
    out["calm grid: ex10 by s5 quartile"] = C.groupby("q").apply(summ)
    out["calm grid: ex10 by s5 quartile, falling only"] = C[C.trend == "falling"].groupby("q").apply(summ)
    out["calm grid: ex10 by s5 quartile, non-falling"] = C[C.trend != "falling"].groupby("q").apply(summ)
    C["neg"] = C["s5"] < 0
    out["calm grid s5<0 by year"] = C[C.neg].groupby("year").apply(summ)
    out["calm grid s5<0 by coin"] = C[C.neg].groupby("coin").apply(summ)
    # sharp-fall presence: within calm, s5<0 with vs without a sharp fall in last 5 days
    C["sharp"] = C["minz5"] <= -2
    out["calm s5<0: with/without sharp fall in last 5d"] = C[C.neg].groupby("sharp").apply(summ)
    # agitated grid
    A = G[G.agit == "agitated"].copy()
    A["q"] = pd.qcut(A["s5"], 4, labels=["q1low", "q2", "q3", "q4high"])
    out["agitated grid: ex10 by s5 quartile"] = A.groupby("q").apply(summ)
    return out
