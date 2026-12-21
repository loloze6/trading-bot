def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(60, min_periods=30).std()
            df = pd.DataFrame({
                "coin": coin, "win": w, "ts": pd.to_datetime(b["timestamp"]),
                "r": r, "nxt": c.shift(-1) / c - 1,
                "trend": b["regime_trend"].astype(str), "agit": b["regime_agitation"].astype(str),
                "pos": b["postRebalance_current_allocation"].astype(float),
            })
            df["z"] = r / sd
            df["ac"] = r.rolling(60, min_periods=30).corr(r.shift(1))
            df["r3z"] = (c / c.shift(3) - 1) / (sd * np.sqrt(3))
            df["yr"] = df["ts"].dt.year
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    cm = d.groupby("coin")["nxt"].mean()
    d["ex"] = d["nxt"] - d["coin"].map(cm)
    d["day"] = d["ts"].dt.floor("D")
    d = d.dropna(subset=["ex", "z"])

    def tday(v, day):
        s = pd.Series(v.values, index=day.values).groupby(level=0).sum()
        return pd.Series({"mean_bps": v.mean() * 1e4, "t": s.mean() / (s.std() / np.sqrt(len(s))) if len(s) > 2 else np.nan, "n": len(v), "days": len(s)})

    out = {}
    d["absz"] = d["z"].abs()
    d["azb"] = pd.cut(d["absz"], [0, 0.5, 1, 1.5, 2, 3, 99])
    out["next excess by |z| (any sign)"] = d.groupby("azb", observed=True).apply(lambda g: tday(g["ex"], g["day"]))
    big = d[d["absz"] > 1.5]
    out["after |z|>1.5: next excess by sign of day"] = big.groupby(np.sign(big["z"])).apply(lambda g: tday(g["ex"], g["day"]))
    out["after |z|>1.5: next excess by trend"] = big.groupby("trend").apply(lambda g: tday(g["ex"], g["day"]))
    out["after |z|>1.5: next excess by agitation"] = big.groupby("agit").apply(lambda g: tday(g["ex"], g["day"]))
    out["after |z|>1.5: next excess by year"] = big.groupby("yr").apply(lambda g: tday(g["ex"], g["day"]))
    out["after |z|>1.5: by coin"] = big.groupby("coin").apply(lambda g: tday(g["ex"], g["day"]))
    # graded: excess on absz, correlation
    from scipy import stats
    rho, p = stats.spearmanr(d["absz"], d["ex"])
    out["spearman |z| vs next excess"] = pd.Series({"rho": rho, "p": p, "n": len(d)})
    # brief's own: signed continuation by sign(ac)*sign(r)*ex
    d["bet"] = np.sign(d["ac"]) * np.sign(d["r"]) * d["ex"]
    out["brief bet ac-sign x last move, by trend"] = d.dropna(subset=["ac"]).groupby("trend").apply(lambda g: tday(g["bet"], g["day"]))
    # continuation by trend (sign(r)*ex)
    d["cont"] = np.sign(d["r"]) * d["ex"]
    out["continuation by trend"] = d.groupby("trend").apply(lambda g: tday(g["cont"], g["day"]))
    # 3-day move continuation (3d z) one-day ahead, falling calm
    d["c3"] = np.sign(d["r3z"]) * d["ex"]
    out["3d-move continuation by trend"] = d.dropna(subset=["r3z"]).groupby("trend").apply(lambda g: tday(g["c3"], g["day"]))
    # falling calm next excess by window
    fc = d[(d["trend"] == "falling") & (d["agit"] == "calm")]
    out["falling calm next excess by year"] = fc.groupby("yr").apply(lambda g: tday(g["ex"], g["day"]))
    return out
