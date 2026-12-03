def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [3, 5, 10]
    rows = []
    chk = []
    for coin, ws in data["bars"].items():
        for w, df in ws.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            c = df["close"].astype(float)
            n = len(df)
            lh = df.get("debug_info.components.low_prox.last_history_value")
            lh = pd.to_numeric(lh, errors="coerce") if lh is not None else pd.Series(np.nan, index=df.index)
            Drec = (1 / lh - 1) * 100
            low30 = c.rolling(30, min_periods=30).min()
            Dcmp = (c / low30 - 1) * 100
            chk.append(pd.DataFrame({"Drec": Drec, "Dcmp": Dcmp}))
            r30 = (c / c.shift(30) - 1) * 100
            yr = pd.to_datetime(df["timestamp"]).dt.year
            for h in H:
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, n, h)
                rows.append(pd.DataFrame({"coin": coin, "w": w, "h": h, "D": Drec.values[idx],
                    "reg": df["regime"].values[idx], "fc": pd.to_numeric(df["forecast"], errors="coerce").values[idx],
                    "r30": r30.values[idx], "fwd": fwd.values[idx], "year": yr.values[idx],
                    "day": pd.to_datetime(df["timestamp"]).dt.floor("D").values[idx]}))
    k = pd.concat(chk).dropna()
    out = {}
    out["check Drec vs Dcmp"] = pd.Series({"n": len(k), "median abs diff": float((k.Drec - k.Dcmp).abs().median()),
                                            "spearman": stats.spearmanr(k.Drec, k.Dcmp).correlation,
                                            "Drec median": float(k.Drec.median())})
    a = pd.concat(rows).dropna(subset=["fwd"])
    a["ex"] = a["fwd"] - a.groupby(["coin", "h"])["fwd"].transform("mean")
    a = a[(a.reg == "unknown")].dropna(subset=["D"])

    def summ(g):
        n = len(g); m = g.ex.mean()
        dd = g.groupby("day").ex.sum(); G = len(dd)
        se = np.sqrt((dd ** 2).sum()) / n * np.sqrt(G / (G - 1)) if G > 1 else np.nan
        return pd.Series({"n": n, "days": G, "mean_ex%": 100 * m, "t_day": m / se if se else np.nan,
                          "mean_fwd%": 100 * g.fwd.mean()})
    a["Dbin"] = pd.cut(a.D, [-0.01, 1, 3, 6, 10, 20, 35, 1e9],
                       labels=["0-1", "1-3", "3-6", "6-10", "10-20", "20-35", ">35"])
    out["choppy h x Dbin"] = a.groupby(["h", "Dbin"], observed=True).apply(summ).round(3)
    out["spearman D vs ex by h"] = pd.Series({h: stats.spearmanr(a[a.h == h].D, a[a.h == h].ex).correlation for h in H})
    b = a[a.h == 5].copy()
    b["Dq"] = pd.qcut(b.D.rank(method="first"), 3, labels=["near", "mid", "far"])
    out["h5 Dthird x year"] = b.groupby(["year", "Dq"], observed=True).apply(summ)[["n", "mean_ex%", "t_day"]].round(2)
    out["h5 Dthird x coin"] = b.groupby(["coin", "Dq"], observed=True).apply(summ)[["n", "mean_ex%", "t_day"]].round(2)
    b["r30bin"] = pd.cut(b.r30, [-100, -10, 0, 10, 1e9])
    out["h5 near third by r30"] = b[b.Dq == "near"].groupby("r30bin", observed=True).apply(summ).round(3)
    out["h5 forecast<0 vs =0"] = b.groupby(b.fc < 0).apply(summ).round(3)
    return out
