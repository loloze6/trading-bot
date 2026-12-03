def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    allret = {}
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].values.astype(float)
            n = len(c)
            for h in (1, 2, 3, 5):
                allret.setdefault((coin, h), [])
                idx = np.arange(0, n - h, h)
                allret[(coin, h)].extend(list(c[idx + h] / c[idx] - 1))
            rng = (b["high"] - b["low"]).astype(float)
            clv = (b["close"] - b["low"]) / rng.replace(0, np.nan)
            wid = rng / b["close"]
            r1prev = b["close"].pct_change()
            d = pd.DataFrame({
                "coin": coin, "w": w, "pos": np.arange(n),
                "clv": clv, "wid": wid, "r_prev": r1prev,
                "fa": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "year": pd.to_datetime(b["timestamp"]).dt.year,
            })
            for h in (1, 2, 3, 5):
                fut = np.full(n, np.nan)
                fut[: n - h] = c[h:] / c[: n - h] - 1
                d[f"f{h}"] = fut
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    for h in (1, 2, 3, 5):
        D[f"x{h}"] = D[f"f{h}"] - D["coin"].map({k[0]: np.mean(v) for k, v in allret.items() if k[1] == h})
    out = {}
    F = D[D["fa"]].dropna(subset=["clv", "x1"])
    F = F.copy()
    F["q"] = pd.qcut(F["clv"], 5, labels=["q1low", "q2", "q3", "q4", "q5high"])
    def summ(g, col):
        return pd.Series({"n": g[col].count(), "mean%": 100 * g[col].mean(),
                          "t": g[col].mean() / (g[col].std() / np.sqrt(g[col].count())) if g[col].count() > 2 else np.nan})
    out["FA clv quintile x1"] = F.groupby("q").apply(lambda g: summ(g, "x1"))
    for h in (2, 3, 5):
        G = F[F["pos"] % h == 0].dropna(subset=[f"x{h}"])
        out[f"FA clv quintile x{h} nonoverlap"] = G.groupby("q").apply(lambda g: summ(g, f"x{h}"))
    # regression slopes of x_h on (0.5 - clv) i.e. lowness
    res = {}
    for h in (1, 2, 3, 5):
        G = F[F["pos"] % h == 0].dropna(subset=[f"x{h}"])
        s = stats.linregress(0.5 - G["clv"], G[f"x{h}"])
        res[f"h{h}"] = {"slope%": 100 * s.slope, "t": s.slope / s.stderr, "n": len(G)}
    out["FA slope of x_h on lowness"] = pd.DataFrame(res).T
    out["FA by coin x1 low vs high"] = F.groupby("coin").apply(lambda g: pd.Series({
        "n": len(g), "low_q1_mean%": 100 * g.loc[g["q"] == "q1low", "x1"].mean(),
        "high_q5_mean%": 100 * g.loc[g["q"] == "q5high", "x1"].mean(),
        "corr_lowness": np.corrcoef(0.5 - g["clv"], g["x1"])[0, 1]}))
    out["FA by year"] = F.groupby("year").apply(lambda g: pd.Series({
        "n": len(g), "low_q1%": 100 * g.loc[g["q"] == "q1low", "x1"].mean(),
        "high_q5%": 100 * g.loc[g["q"] == "q5high", "x1"].mean(),
        "corr": np.corrcoef(0.5 - g["clv"], g["x1"])[0, 1]}))
    # width interaction
    F["wq"] = pd.qcut(F["wid"], 3, labels=["narrow", "mid", "wide"])
    out["FA width x clv lower-half vs upper x1"] = F.groupby("wq").apply(lambda g: pd.Series({
        "n": len(g), "lowhalf%": 100 * g.loc[g["clv"] < 0.5, "x1"].mean(),
        "uphalf%": 100 * g.loc[g["clv"] >= 0.5, "x1"].mean(),
        "corr": np.corrcoef(0.5 - g["clv"], g["x1"])[0, 1]}))
    # prior day return sign interaction
    F["down_day"] = F["r_prev"] < 0
    out["FA prior day sign x clv"] = F.groupby(["down_day", "q"]).apply(lambda g: summ(g, "x1"))
    # outside regime comparison
    O = D[~D["fa"]].dropna(subset=["clv", "x1"]).copy()
    O["q"] = pd.qcut(O["clv"], 5, labels=["q1low", "q2", "q3", "q4", "q5high"])
    out["nonFA clv quintile x1"] = O.groupby("q").apply(lambda g: summ(g, "x1"))
    out["FA prior day return quintile x1"] = F.groupby(pd.qcut(F["r_prev"], 5)).apply(lambda g: summ(g, "x1"))
    return out
