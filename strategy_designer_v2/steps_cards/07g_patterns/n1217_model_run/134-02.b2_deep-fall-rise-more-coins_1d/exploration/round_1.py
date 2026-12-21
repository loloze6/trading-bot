def explore(data):
    import pandas as pd, numpy as np
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.sort_values("timestamp").copy()
            r = b["close"].pct_change()
            s20 = r.rolling(20, min_periods=20).std()
            d = pd.DataFrame({
                "coin": coin, "win": w,
                "ts": pd.to_datetime(b["timestamp"]),
                "r": r, "z": r / s20, "nxt": b["close"].shift(-1) / b["close"] - 1,
                "r5": b["close"] / b["close"].shift(5) - 1,
                "rng": (b["high"] - b["low"]) / b["close"],
                "cl": (b["close"] - b["low"]) / (b["high"] - b["low"]),
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "pos": b["postRebalance_current_allocation"],
                "volr": b["volume"] / b["volume"].rolling(20, min_periods=20).mean(),
            })
            d["s20"] = s20
            d["s20rank"] = s20.rolling(250, min_periods=60).rank(pct=True)
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D = D.dropna(subset=["nxt", "r"])
    mu = D.groupby("coin")["nxt"].mean()
    D["ex"] = D["nxt"] - D["coin"].map(mu)
    D["day"] = D["ts"].dt.floor("D")

    def stat(g):
        dd = g.groupby("day")["ex"].sum()
        n = g["ex"].count()
        nd = len(dd)
        se = np.sqrt(((g["ex"] - g["ex"].mean()).groupby(g["day"]).sum() ** 2).sum()) / n if n > 1 else np.nan
        return pd.Series({"n": n, "days": nd, "mean_ex_%": 100 * g["ex"].mean(), "t": g["ex"].mean() / se if se else np.nan})

    out = {}
    Z = D.dropna(subset=["z"]).copy()
    Z["zbin"] = pd.cut(Z["z"], [-99, -2.5, -1.5, -1, -0.5, 0, 0.5, 1, 1.5, 2.5, 99])
    out["by_z"] = Z.groupby("zbin", observed=True).apply(stat)
    Z["reg"] = Z["trend"].astype(str) + "_" + Z["agit"].astype(str)
    out["by_regime"] = Z.groupby("reg").apply(stat)
    big_dn = Z[Z["z"] < -1.5]
    big_up = Z[Z["z"] > 1.5]
    out["bigdown_by_regime"] = big_dn.groupby("reg").apply(stat)
    out["bigup_by_regime"] = big_up.groupby("reg").apply(stat)
    out["by_weekday"] = Z.groupby(Z["ts"].dt.weekday).apply(stat)
    Z["volq"] = pd.qcut(Z["s20rank"], 4, labels=False, duplicates="drop")
    out["by_volrank"] = Z.groupby("volq").apply(stat)
    Z["r5q"] = pd.qcut(Z["r5"], 5, labels=False)
    out["by_r5_quint"] = Z.groupby("r5q").apply(stat)
    Z["clq"] = pd.cut(Z["cl"], [-0.01, 0.2, 0.4, 0.6, 0.8, 1.01])
    out["by_closeloc"] = Z.groupby("clq", observed=True).apply(stat)
    out["bigdown_by_closeloc"] = big_dn.assign(clq=pd.cut(big_dn["cl"], [-0.01, 0.33, 0.66, 1.01])).groupby("clq", observed=True).apply(stat)
    out["bigdown_by_volume"] = big_dn.assign(vq=pd.qcut(big_dn["volr"], 3, labels=False)).groupby("vq").apply(stat)
    out["by_year"] = Z.groupby(Z["ts"].dt.year).apply(stat)
    # book days
    dl = []
    for coin, ws in data["days"].items():
        for w, d in ws.items():
            dl.append(d.assign(coin=coin, win=w))
    B = pd.concat(dl)
    bd = B.groupby("day")[["book_return", "coin_return"]].mean().dropna()
    out["book_vs_hold_corr"] = float(bd.corr().iloc[0, 1])
    out["book_mean_bps"] = float(bd["book_return"].mean() * 1e4)
    out["hold_mean_bps"] = float(bd["coin_return"].mean() * 1e4)
    return out
