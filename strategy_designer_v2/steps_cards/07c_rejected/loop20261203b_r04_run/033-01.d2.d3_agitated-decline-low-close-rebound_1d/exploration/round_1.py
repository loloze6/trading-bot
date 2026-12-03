def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            rng = (b["high"] - b["low"])
            clv = np.where(rng > 0, (b["close"] - b["low"]) / rng.replace(0, np.nan), np.nan)
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "ts": pd.to_datetime(b["timestamp"]),
                "clv": clv,
                "dayret": b["close"] / b["open"] - 1,
                "rangepct": rng / b["close"],
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
            })
            for h in (1, 2, 3, 5):
                d[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            d["ret5"] = b["close"] / b["close"].shift(5) - 1
            rows.append(d)
    df = pd.concat(rows, ignore_index=True)
    df["dayk"] = df["ts"].dt.floor("D").astype("int64")
    out = {}
    # drift per coin per horizon, non-overlapping grid
    drift = {}
    for h in (1, 2, 3, 5):
        g = df[(df["pos"] % h == 0)]
        drift[h] = g.groupby("coin")[f"f{h}"].mean()
    for h in (1, 2, 3, 5):
        df[f"x{h}"] = df[f"f{h}"] - df["coin"].map(drift[h])
    df["reg"] = df["trend"].astype(str) + "_" + df["agit"].astype(str)
    fa = df[df["reg"] == "falling_agitated"].copy()
    out["n_falling_agitated_bars"] = len(fa)
    fa["clvq"] = pd.qcut(fa["clv"], 5, labels=False)

    def ctab(sub, col, key):
        r = []
        for k, g in sub.dropna(subset=[col]).groupby(key):
            s = g.groupby("dayk")[col].sum(); n = g.groupby("dayk")[col].count()
            m = g[col].mean()
            dev = (g[col] - m).groupby(g["dayk"]).sum()
            se = np.sqrt((dev**2).sum()) / len(g) if len(g) > 1 else np.nan
            r.append({key if isinstance(key, str) else "k": k, "n": len(g), "days": g["dayk"].nunique(),
                      "mean_bp": m * 1e4, "t": m / se if se else np.nan})
        return pd.DataFrame(r)

    for h in (1, 2, 3, 5):
        sub = fa[fa["pos"] % h == 0]
        out[f"FA clv quintile x{h}"] = ctab(sub, f"x{h}", "clvq")
    # all regimes, h1, bottom vs top quintile
    df["clvq"] = df.groupby("reg")["clv"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop") if s.notna().sum() > 50 else np.nan)
    r = []
    for reg, g in df.groupby("reg"):
        for q in (0, 4):
            gg = g[g["clvq"] == q].dropna(subset=["x1"])
            if len(gg) < 20: continue
            m = gg["x1"].mean(); dev = (gg["x1"] - m).groupby(gg["dayk"]).sum()
            se = np.sqrt((dev**2).sum()) / len(gg)
            r.append({"reg": reg, "q": q, "n": len(gg), "mean_bp": m * 1e4, "t": m / se})
    out["all regimes q0 vs q4 x1"] = pd.DataFrame(r)
    # FA low-half closes: by coin, year
    lo = fa[fa["clv"] < 0.5].dropna(subset=["x1"])
    lo["year"] = lo["ts"].dt.year
    out["FA lowhalf by coin"] = lo.groupby("coin")["x1"].agg(["count", "mean"]).assign(mean=lambda x: x["mean"] * 1e4)
    out["FA lowhalf by year"] = lo.groupby("year")["x1"].agg(["count", "mean"]).assign(mean=lambda x: x["mean"] * 1e4)
    # FA: low close split by day's own return sign, and by range size
    fa2 = fa.dropna(subset=["x1"]).copy()
    fa2["down"] = np.where(fa2["dayret"] < 0, "down", "up")
    fa2["lowclose"] = np.where(fa2["clv"] < 0.5, "low", "high")
    fa2["wide"] = pd.qcut(fa2["rangepct"], 3, labels=["narrow", "mid", "wide"])
    out["FA x1 by down/lowclose"] = fa2.groupby(["down", "lowclose"])["x1"].agg(["count", "mean"]).assign(mean=lambda x: x["mean"] * 1e4)
    out["FA x1 by width/lowclose"] = fa2.groupby(["wide", "lowclose"])["x1"].agg(["count", "mean"]).assign(mean=lambda x: x["mean"] * 1e4)
    fa2["r5q"] = pd.qcut(fa2["ret5"], 3, labels=["deepfall", "mid", "rise"])
    out["FA x1 by 5d ret/lowclose"] = fa2.groupby(["r5q", "lowclose"])["x1"].agg(["count", "mean"]).assign(mean=lambda x: x["mean"] * 1e4)
    # Spearman clv vs x1, x3 in FA
    out["FA spearman clv x1"] = str(stats.spearmanr(fa2["clv"], fa2["x1"], nan_policy="omit"))
    out["FA dayret quintile x1"] = fa2.groupby(pd.qcut(fa2["dayret"], 5, labels=False))["x1"].agg(["count", "mean"]).assign(mean=lambda x: x["mean"] * 1e4)
    return out
