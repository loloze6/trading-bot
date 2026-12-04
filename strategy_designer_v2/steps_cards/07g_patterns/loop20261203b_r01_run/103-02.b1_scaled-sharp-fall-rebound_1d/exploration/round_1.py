def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"]
            r1 = c.pct_change()
            vol = r1.rolling(90, min_periods=20).std()
            d = pd.DataFrame({
                "coin": coin, "w": w,
                "z": r1 / vol,
                "nxt": c.shift(-1) / c - 1,
                "nxt3": c.shift(-3) / c - 1,
                "vol": vol,
                "clv": (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan),
                "rng": (b["high"] - b["low"]) / c / vol,
                "r5": c / c.shift(5) - 1,
                "r20": c / c.shift(20) - 1,
                "vrat": b["volume"] / b["volume"].rolling(20, min_periods=10).mean(),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "yr": pd.to_datetime(b["timestamp"]).dt.year,
                "ca": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated"),
                "pos": b["postRebalance_current_allocation"],
            })
            d["r5z"] = d["r5"] / (vol * np.sqrt(5))
            d["r20z"] = d["r20"] / (vol * np.sqrt(20))
            d["pos_n3"] = np.arange(len(d)) % 3 == 0
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    drift = D.groupby("coin")["nxt"].mean()
    D["ex"] = D["nxt"] - D["coin"].map(drift)
    A = D[D["ca"] & D["nxt"].notna() & D["z"].notna()].copy()

    def summ(g, col="ex"):
        x = g[col].dropna()
        n = len(x)
        return pd.Series({"n": n, "mean%": 100 * x.mean() if n else np.nan,
                          "t": x.mean() / (x.std() / np.sqrt(n)) if n > 2 else np.nan})

    out = {}
    out["n_ca_bars"] = len(A)
    A["zb"] = pd.cut(A["z"], [-99, -2, -1.5, -1, -0.5, 0, 0.5, 1, 1.5, 2, 99])
    out["by_z"] = A.groupby("zb", observed=True).apply(summ)
    dn = A[A["z"] < 0].copy()
    dn["clvb"] = pd.cut(dn["clv"], [-0.01, 0.2, 0.4, 0.6, 0.8, 1.01])
    out["down_by_clv"] = dn.groupby("clvb", observed=True).apply(summ)
    dn["r5b"] = pd.qcut(dn["r5z"], 4)
    out["down_by_prior5z"] = dn.groupby("r5b", observed=True).apply(summ)
    dn["r20b"] = pd.qcut(dn["r20z"], 4)
    out["down_by_prior20z"] = dn.groupby("r20b", observed=True).apply(summ)
    dn["vb"] = pd.qcut(dn["vrat"], 4)
    out["down_by_volratio"] = dn.groupby("vb", observed=True).apply(summ)
    dn["rb"] = pd.qcut(dn["rng"], 4)
    out["down_by_range"] = dn.groupby("rb", observed=True).apply(summ)
    out["down_by_weekday"] = dn.groupby("wd").apply(summ)
    out["all_by_weekday"] = A.groupby("wd").apply(summ)
    A["r5b"] = pd.qcut(A["r5z"], 5)
    out["all_by_prior5z"] = A.groupby("r5b", observed=True).apply(summ)
    A["r20b"] = pd.qcut(A["r20z"], 5)
    out["all_by_prior20z"] = A.groupby("r20b", observed=True).apply(summ)
    out["by_coin_down_z<-1"] = A[A["z"] < -1].groupby("coin").apply(summ)
    out["by_year_down_z<-1"] = A[A["z"] < -1].groupby("yr").apply(summ)
    # 3-day after sharp falls, nonoverlap grid
    g3 = A[A["pos_n3"]]
    g3 = g3.assign(zb=pd.cut(g3["z"], [-99, -1.5, -0.5, 0.5, 1.5, 99]))
    d3 = D.groupby("coin")["nxt3"].mean()
    g3 = g3.assign(ex3=g3["nxt3"] - g3["coin"].map(d3))
    out["by_z_3day_grid"] = g3.groupby("zb", observed=True).apply(lambda g: summ(g, "ex3"))
    return out
