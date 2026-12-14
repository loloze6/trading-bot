def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            f = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "ca": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated"),
                "past5": c / c.shift(5) - 1, "past20": c / c.shift(20) - 1, "past40": c / c.shift(40) - 1,
                "vol10": r1.rolling(10).std(), "vol40": r1.rolling(40).std(),
                "rng": (b["high"] - b["low"]) / c,
                "clpos": (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "alloc": b["postRebalance_current_allocation"],
            })
            f["vr"] = f["vol10"] / f["vol40"]
            f["hi20"] = c / c.rolling(20).max() - 1
            for h in (5, 10, 20):
                f[f"fw{h}"] = c.shift(-h) / c - 1
            f["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(f)
    d = pd.concat(rows, ignore_index=True)
    res = {}
    for h in (5, 10, 20):
        g = d[(d["pos"] % h == 0) & d[f"fw{h}"].notna()].copy()
        drift = g.groupby("coin")[f"fw{h}"].mean()
        g["ex"] = g[f"fw{h}"] - g["coin"].map(drift)
        ca = g[g["ca"]]
        res[f"h{h}_ca_mean_ex"] = round(ca["ex"].mean(), 4)
        res[f"h{h}_ca_t"] = round(stats.ttest_1samp(ca["ex"].dropna(), 0).statistic, 2)
        res[f"h{h}_ca_n"] = len(ca)
        tab = []
        for feat in ["past5", "past20", "past40", "vr", "hi20", "rng", "clpos", "vol10"]:
            x = ca[[feat, "ex"]].dropna()
            if len(x) > 10:
                rho, p = stats.spearmanr(x[feat], x["ex"])
                xa = g[[feat, "ex"]].dropna()
                rho_all, p_all = stats.spearmanr(xa[feat], xa["ex"])
                tab.append([feat, len(x), round(rho, 3), round(p, 3), round(rho_all, 3), round(p_all, 3)])
        res[f"h{h}_ca_spearman"] = pd.DataFrame(tab, columns=["feat", "n", "rho_ca", "p_ca", "rho_all", "p_all"])
    # quintiles on 5-bar grid in ca
    g = d[(d["pos"] % 5 == 0) & d["fw5"].notna()].copy()
    drift = g.groupby("coin")["fw5"].mean(); g["ex"] = g["fw5"] - g["coin"].map(drift)
    ca = g[g["ca"]]
    for feat in ["past20", "vr", "past5"]:
        x = ca[[feat, "ex"]].dropna()
        x["q"] = pd.qcut(x[feat], 4, labels=False)
        res[f"q_{feat}_h5"] = x.groupby("q")["ex"].agg(["count", "mean", "std"]).round(4)
    res["ca_by_coin_h5"] = ca.groupby("coin")["ex"].agg(["count", "mean"]).round(4)
    res["ca_by_year_h5"] = ca.groupby("year")["ex"].agg(["count", "mean"]).round(4)
    res["ca_by_wd_1d"] = d[d["ca"]].assign(fw1=lambda z: z["fw5"]).groupby("wd")["fw5"].count()
    res["ca_share_bars"] = round(d["ca"].mean(), 3)
    return res
