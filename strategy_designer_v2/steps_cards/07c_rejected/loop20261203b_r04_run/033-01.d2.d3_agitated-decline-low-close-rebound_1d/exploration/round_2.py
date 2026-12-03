def explore(data):
    import pandas as pd, numpy as np
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            rng = (b["high"] - b["low"])
            mid = (b["high"] + b["low"]) / 2
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "ts": pd.to_datetime(b["timestamp"]),
                "clv": (b["close"] - b["low"]) / rng.replace(0, np.nan),
                "dayret": b["close"] / b["open"] - 1,
                "below_mid": (mid - b["close"]) / b["close"],
                "rangepct": rng / b["close"],
                "reg": b["regime_trend"].astype(str) + "_" + b["regime_agitation"].astype(str),
            })
            for h in (1, 2, 3):
                d[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            rows.append(d)
    df = pd.concat(rows, ignore_index=True)
    df["dayk"] = df["ts"].dt.floor("D").astype("int64")
    df["year"] = df["ts"].dt.year
    for h in (1, 2, 3):
        dr = df[df["pos"] % h == 0].groupby("coin")[f"f{h}"].mean()
        df[f"x{h}"] = df[f"f{h}"] - df["coin"].map(dr)

    def ct(g, col):
        g = g.dropna(subset=[col])
        if len(g) < 5: return pd.Series({"n": len(g), "days": np.nan, "mean_bp": np.nan, "t": np.nan})
        m = g[col].mean(); dev = (g[col] - m).groupby(g["dayk"]).sum()
        D = len(dev); se = np.sqrt((dev**2).sum() * D / max(D - 1, 1)) / len(g)
        return pd.Series({"n": len(g), "days": D, "mean_bp": m * 1e4, "t": m / se})

    fa = df[df["reg"] == "falling_agitated"].copy()
    out = {}
    # graded: day's own return quintile, h1 and h2
    fa["drq"] = pd.qcut(fa["dayret"], 5, labels=False)
    out["FA dayret q x1"] = fa.groupby("drq").apply(lambda g: ct(g, "x1"))
    out["FA dayret q x2 (grid)"] = fa[fa["pos"] % 2 == 0].groupby("drq").apply(lambda g: ct(g, "x2"))
    out["FA dayret q f1 total"] = fa.groupby("drq").apply(lambda g: ct(g, "f1"))
    # graded: close's distance below its mid in % of price
    fa["bm"] = fa["below_mid"].clip(lower=0)
    fa["bmq"] = pd.qcut(fa["below_mid"], 5, labels=False)
    out["FA below_mid q x1"] = fa.groupby("bmq").apply(lambda g: ct(g, "x1"))
    # down days only: weighted by fall size
    dn = fa[fa["dayret"] < 0].dropna(subset=["x1"]).copy()
    dn["w"] = -dn["dayret"]
    wm = (dn["w"] * dn["x1"]).sum() / dn["w"].sum()
    dev = (dn["w"] * (dn["x1"] - wm)).groupby(dn["dayk"]).sum()
    D = len(dev); se = np.sqrt((dev**2).sum() * D / (D - 1)) / dn["w"].sum()
    out["FA down days fall-weighted x1"] = pd.Series({"n": len(dn), "days": D, "wmean_bp": wm * 1e4, "t": wm / se})
    # down days: by coin, by year (fall-weighted not needed; top two dayret quintile 0)
    big = fa[fa["drq"] == 0]
    out["FA biggest-fall q0 by coin"] = big.groupby("coin").apply(lambda g: ct(g, "x1"))
    out["FA biggest-fall q0 by year"] = big.groupby("year").apply(lambda g: ct(g, "x1"))
    out["FA biggest-fall q0 by window"] = big.groupby("win").apply(lambda g: ct(g, "x1"))
    # within down days: low close vs high close
    dn2 = fa[fa["dayret"] < 0].copy()
    dn2["lc"] = np.where(dn2["clv"] < 0.5, "low", "high")
    out["FA down days by close half"] = dn2.groupby("lc").apply(lambda g: ct(g, "x1"))
    # same down-day quintile in other regimes for context
    df["drq"] = df.groupby("reg")["dayret"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop"))
    out["all regimes dayret q0 x1"] = df[df["drq"] == 0].groupby("reg").apply(lambda g: ct(g, "x1"))
    return out
