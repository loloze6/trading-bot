def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r = c.pct_change()
            s20 = r.rolling(20, min_periods=20).std()
            z = r / s20
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            cl = (b["close"] - b["low"]) / rng
            f2 = c.shift(-2) / c - 1
            f5 = c.shift(-5) / c - 1
            r5p = c / c.shift(5) - 1
            volrel = b["volume"] / b["volume"].rolling(20, min_periods=20).mean()
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "z": z, "r": r, "cl": cl, "f2": f2, "f5": f5, "r5p": r5p, "volrel": volrel,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "alloc": b["postRebalance_current_allocation"],
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    g2 = d[d["pos"] % 2 == 0].dropna(subset=["f2"]).copy()
    drift = g2.groupby("coin")["f2"].mean()
    g2["u2"] = g2["f2"] - g2["coin"].map(drift)
    g2["reg"] = g2["trend"].astype(str) + "_" + g2["agit"].astype(str)

    def summ(x):
        x = x.dropna(subset=["u2"])
        if len(x) < 5:
            return pd.Series({"n": len(x), "mean_u2": np.nan, "t_day": np.nan, "days": 0})
        s = x.groupby("day")["u2"].sum()
        m = x["u2"].mean()
        dev = x.assign(dv=x["u2"] - m).groupby("day")["dv"].sum()
        D = len(dev)
        se = np.sqrt((dev**2).sum() * D / max(D - 1, 1)) / len(x)
        return pd.Series({"n": len(x), "mean_u2": m, "t_day": m / se if se > 0 else np.nan, "days": D})

    g2["zbin"] = pd.cut(g2["z"], [-99, -2, -1, -0.3, 0.3, 1, 2, 99])
    out = {}
    out["by_reg_zbin"] = g2.groupby(["reg", "zbin"], observed=True).apply(summ).reset_index()
    out["all_zbin"] = g2.groupby("zbin", observed=True).apply(summ).reset_index()
    # spearman z vs u2 per regime
    sp = []
    for reg, x in g2.dropna(subset=["z", "u2"]).groupby("reg"):
        if len(x) > 30:
            rho, p = stats.spearmanr(x["z"], x["u2"])
            sp.append({"reg": reg, "n": len(x), "rho": rho, "p": p})
    out["spearman_z_u2_by_reg"] = pd.DataFrame(sp)
    # choppy agitated falls: close location
    ca = g2[(g2["reg"] == "choppy_agitated") & (g2["z"] < -1)].copy()
    ca["clbin"] = pd.cut(ca["cl"], [-0.01, 0.33, 0.66, 1.01])
    out["chopag_fall_by_closeloc"] = ca.groupby("clbin", observed=True).apply(summ).reset_index()
    # up shocks by close location, all regimes
    up = g2[g2["z"] > 1].copy()
    up["clbin"] = pd.cut(up["cl"], [-0.01, 0.33, 0.66, 1.01])
    out["up_shock_by_closeloc"] = up.groupby("clbin", observed=True).apply(summ).reset_index()
    dn = g2[g2["z"] < -1].copy()
    dn["clbin"] = pd.cut(dn["cl"], [-0.01, 0.33, 0.66, 1.01])
    out["down_shock_by_closeloc"] = dn.groupby("clbin", observed=True).apply(summ).reset_index()
    out["by_weekday"] = g2.groupby("wd").apply(summ).reset_index()
    return out
