def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r = c.pct_change()
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "close": c,
                "r20": c / c.shift(20) - 1,
                "up20": (r > 0).astype(float).where(r.notna()).rolling(20).mean(),
                "vol20": r.rolling(20).std(),
                "raw": pd.to_numeric(b.get("debug_info.components.excess_rise.last_history_value"), errors="coerce"),
                "fc": pd.to_numeric(b["forecast"], errors="coerce"),
                "inreg": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                "year": pd.to_datetime(b["timestamp"]).dt.year,
            })
            for h in [1, 3, 5, 10, 20]:
                df[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    D["r20n"] = D["r20"] / (D["vol20"] * np.sqrt(20))
    summ = []
    terc = []
    for h in [1, 3, 5, 10, 20]:
        g = D[D["pos"] % h == 0].copy()
        drift = g.groupby("coin")[f"f{h}"].mean()
        g["ex"] = g[f"f{h}"] - g["coin"].map(drift)
        s = g[g["inreg"]].dropna(subset=["ex", "up20", "r20"])
        # simple regressions
        def tval(x, y):
            if len(x) < 10: return np.nan
            return stats.linregress(x, y).rvalue * np.sqrt((len(x) - 2) / max(1e-12, 1 - stats.linregress(x, y).rvalue ** 2))
        X = np.column_stack([np.ones(len(s)), s["up20"], s["r20n"].fillna(0)])
        beta, *_ = np.linalg.lstsq(X, s["ex"].values, rcond=None)
        res = s["ex"].values - X @ beta
        cov = np.linalg.inv(X.T @ X) * (res @ res) / (len(s) - 3)
        summ.append({"h": h, "n": len(s), "mean_ex%": s["ex"].mean() * 100,
                     "t_mean": s["ex"].mean() / s["ex"].std() * np.sqrt(len(s)),
                     "t_raw": tval(s.dropna(subset=["raw"])["raw"], s.dropna(subset=["raw"])["ex"]),
                     "t_r20": tval(s["r20"], s["ex"]), "t_up20": tval(s["up20"], s["ex"]),
                     "t_up20|r20n": beta[1] / np.sqrt(cov[1, 1]), "t_r20n|up": beta[2] / np.sqrt(cov[2, 2])})
        s = s.copy()
        s["upq"] = pd.qcut(s["up20"].rank(method="first"), 3, labels=["lowUp", "midUp", "highUp"])
        s["rq"] = pd.qcut(s["r20"].rank(method="first"), 3, labels=["lowR", "midR", "highR"])
        t = s.groupby(["upq", "rq"], observed=True)["ex"].agg(["mean", "count"])
        t["mean"] *= 100
        t["h"] = h
        terc.append(t.reset_index())
    out["regressions_inregime"] = pd.DataFrame(summ)
    T = pd.concat(terc)
    out["terciles_h5_h10"] = T[T["h"].isin([5, 10])]
    out["terciles_h1_h20"] = T[T["h"].isin([1, 20])]
    # by coin and year at h=5, up20 slope
    g = D[(D["pos"] % 5 == 0) & D["inreg"]].copy()
    drift = D[D["pos"] % 5 == 0].groupby("coin")["f5"].mean()
    g["ex"] = g["f5"] - g["coin"].map(drift)
    g = g.dropna(subset=["ex", "up20"])
    out["h5_by_coin"] = g.groupby("coin").apply(lambda x: pd.Series({"n": len(x), "mean_ex%": x["ex"].mean()*100,
        "corr_up": x["ex"].corr(x["up20"]), "corr_r20": x["ex"].corr(x["r20"])}))
    out["h5_by_year"] = g.groupby("year").apply(lambda x: pd.Series({"n": len(x), "mean_ex%": x["ex"].mean()*100,
        "corr_up": x["ex"].corr(x["up20"]), "corr_r20": x["ex"].corr(x["r20"])}))
    out["inreg_share"] = float(D["inreg"].mean())
    return out
