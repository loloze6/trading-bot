def explore(data):
    import pandas as pd, numpy as np
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.sort_values("timestamp").copy()
            r = b["close"].pct_change()
            s20 = r.rolling(20, min_periods=20).std()
            d = pd.DataFrame({
                "coin": coin, "win": w, "wn": int(w[1:]),
                "ts": pd.to_datetime(b["timestamp"]),
                "r": r, "z": r / s20, "nxt": b["close"].shift(-1) / b["close"] - 1,
                "nxt3": b["close"].shift(-3) / b["close"] - 1,
                "r5": b["close"] / b["close"].shift(5) - 1,
                "r20": b["close"] / b["close"].shift(20) - 1,
                "cl": (b["close"] - b["low"]) / (b["high"] - b["low"]),
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "volr": b["volume"] / b["volume"].rolling(20, min_periods=20).mean(),
            })
            d["z5"] = d["r5"] / (s20 * np.sqrt(5))
            rows.append(d)
    D = pd.concat(rows, ignore_index=True).dropna(subset=["nxt", "z"])
    mu = D.groupby("coin")["nxt"].mean()
    D["ex"] = D["nxt"] - D["coin"].map(mu)
    D["day"] = D["ts"].dt.floor("D")
    D["reg"] = D["trend"].astype(str) + "_" + D["agit"].astype(str)
    D["half"] = np.where(D["wn"] <= 9, "w1-9", "w10-18")

    def stat(g):
        n = g["ex"].count()
        if n < 3:
            return pd.Series({"n": n, "days": np.nan, "mean_ex_%": np.nan, "t": np.nan})
        se = np.sqrt(((g["ex"] - g["ex"].mean()).groupby(g["day"]).sum() ** 2).sum()) / n
        return pd.Series({"n": n, "days": g["day"].nunique(), "mean_ex_%": 100 * g["ex"].mean(), "t": g["ex"].mean() / se})

    out = {}
    up = D[D["z"] > 1.5]
    dn = D[D["z"] < -1.5]
    out["bigup_by_closeloc"] = up.assign(c=pd.cut(up["cl"], [-0.01, 0.33, 0.66, 1.01])).groupby("c", observed=True).apply(stat)
    out["bigup_by_half"] = up.groupby("half").apply(stat)
    out["bigdown_by_half"] = dn.groupby("half").apply(stat)
    out["bigup_trend_half"] = up.groupby(["trend", "half"]).apply(stat)
    out["bigdown_trend_half"] = dn.groupby(["trend", "half"]).apply(stat)
    # graded |z| within each trend: correlation of |z| with ex
    def gcorr(g):
        x = g["z"].abs(); y = g["ex"]
        rr = np.corrcoef(x, y)[0, 1]
        return pd.Series({"n": len(g), "corr_absz_ex": rr, "t_approx": rr * np.sqrt(len(g) - 2)})
    out["absz_corr_by_trend"] = D.groupby("trend").apply(gcorr)
    out["signedz_corr_by_trend"] = D.groupby("trend").apply(
        lambda g: pd.Series({"n": len(g), "corr": np.corrcoef(g["z"], g["ex"])[0, 1]}))
    # falling calm: what is negative
    fc = D[D["reg"] == "falling_calm"]
    out["fc_by_z"] = fc.assign(b=pd.cut(fc["z"], [-99, -1, 0, 1, 99])).groupby("b", observed=True).apply(stat)
    out["fc_by_half"] = fc.groupby("half").apply(stat)
    # choppy agitated: any short-side pattern by 5-day stretch
    ca = D[D["reg"] == "choppy_agitated"]
    out["ca_by_z5"] = ca.assign(b=pd.qcut(ca["z5"], 4, labels=False)).groupby("b").apply(stat)
    out["all_by_z5"] = D.assign(b=pd.cut(D["z5"], [-99, -2, -1, 0, 1, 2, 99])).groupby("b", observed=True).apply(stat)
    out["all_z5_by_half"] = D.assign(b=pd.cut(D["z5"], [-99, -1, 1, 99])).groupby(["b", "half"], observed=True).apply(stat)
    return out
