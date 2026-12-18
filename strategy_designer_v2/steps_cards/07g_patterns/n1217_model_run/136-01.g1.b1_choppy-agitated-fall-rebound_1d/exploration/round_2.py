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
            z3 = (c / c.shift(3) - 1) / (s20 * np.sqrt(3))
            pv = b["postRebalance_total_value"].astype(float)
            bret = pv.shift(-1) / pv - 1
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "z": z, "z3": z3, "cl": cl, "f2": f2, "f5": f5, "s20": s20,
                "trend": b["regime_trend"].astype(str), "agit": b["regime_agitation"].astype(str),
                "alloc": b["postRebalance_current_allocation"].astype(float), "bret": bret,
                "fc": b["forecast"].astype(float),
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    d["reg"] = d["trend"] + "_" + d["agit"]

    def summ_col(x, col):
        x = x.dropna(subset=[col])
        if len(x) < 5:
            return pd.Series({"n": len(x), "mean": np.nan, "t_day": np.nan, "days": 0})
        m = x[col].mean()
        dev = x.assign(dv=x[col] - m).groupby("day")["dv"].sum()
        D = len(dev)
        se = np.sqrt((dev**2).sum() * D / max(D - 1, 1)) / len(x)
        return pd.Series({"n": len(x), "mean": m, "t_day": m / se if se > 0 else np.nan, "days": D})

    out = {}
    g2 = d[d["pos"] % 2 == 0].dropna(subset=["f2"]).copy()
    g2["u2"] = g2["f2"] - g2["coin"].map(g2.groupby("coin")["f2"].mean())
    g2["zbin"] = pd.cut(g2["z"], [-99, -2, -1, -0.3, 0.3, 1, 2, 99])
    rs = g2[g2["trend"] == "rising"]
    out["rising_reg_zbin_u2"] = rs.groupby(["reg", "zbin"], observed=True).apply(lambda x: summ_col(x, "u2")).reset_index()

    g5 = d[d["pos"] % 5 == 0].dropna(subset=["f5"]).copy()
    g5["u5"] = g5["f5"] - g5["coin"].map(g5.groupby("coin")["f5"].mean())
    g5["zbin"] = pd.cut(g5["z"], [-99, -1.5, -0.5, 0.5, 1.5, 99])
    out["reg_zbin_u5"] = g5[g5["reg"].isin(["choppy_agitated", "choppy_calm", "rising_calm", "falling_agitated"])].groupby(["reg", "zbin"], observed=True).apply(lambda x: summ_col(x, "u5")).reset_index()
    sp = []
    for reg, x in g5.dropna(subset=["z", "u5"]).groupby("reg"):
        if len(x) > 30:
            rho, p = stats.spearmanr(x["z"], x["u5"]); sp.append({"reg": reg, "n": len(x), "rho_z_u5": rho, "p": p})
            rho3, p3 = stats.spearmanr(x["z3"].fillna(0), x["u5"]); sp[-1].update({"rho_z3_u5": rho3, "p3": p3})
    out["spearman_u5_by_reg"] = pd.DataFrame(sp)

    # book: daily returns (bar = day), in position
    inpos = d[d["alloc"].abs() > 1e-9].dropna(subset=["bret"]).copy()
    inpos["fcq"] = pd.qcut(inpos["fc"].rank(method="first"), 4, labels=False)
    out["book_by_fc_quartile"] = inpos.groupby("fcq").apply(lambda x: summ_col(x, "bret")).reset_index()
    inpos["s20q"] = pd.qcut(inpos["s20"].rank(method="first"), 3, labels=False)
    out["book_by_vol_tercile"] = inpos.groupby("s20q").apply(lambda x: summ_col(x, "bret")).reset_index()
    inpos["clb"] = pd.cut(inpos["cl"], [-0.01, 0.33, 0.66, 1.01])
    # top/bottom days share
    bb = inpos["bret"].sort_values()
    out["book_total_and_extremes"] = pd.Series({"n_days": len(bb), "sum": bb.sum(),
        "sum_top10": bb.tail(10).sum(), "sum_bottom10": bb.head(10).sum(),
        "mean_z_top10": inpos.loc[bb.tail(10).index, "z"].mean(),
        "mean_z_bottom10": inpos.loc[bb.head(10).index, "z"].mean()})
    # holding duration effect: book return by days since entry
    out["book_by_window_count"] = inpos.groupby("win")["bret"].agg(["count", "mean"]).reset_index()
    return out
