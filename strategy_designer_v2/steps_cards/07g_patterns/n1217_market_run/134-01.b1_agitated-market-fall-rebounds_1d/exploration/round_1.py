def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            d = pd.DataFrame({
                "coin": coin, "win": w,
                "ts": pd.to_datetime(b["timestamp"]),
                "mret": b["market_return"].astype(float),
                "r0": c / c.shift(1) - 1,
                "r1": c.shift(-1) / c - 1,
                "r5": c.shift(-5) / c - 1,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "fc": b["forecast"].astype(float),
                "alloc": b["postRebalance_current_allocation"].astype(float),
            })
            d["mabs30"] = d["mret"].abs().shift(1).rolling(30, min_periods=20).mean()
            d["mz"] = d["mret"] / d["mabs30"]
            d["cabs30"] = d["r0"].abs().shift(1).rolling(30, min_periods=20).mean()
            d["cz"] = d["r0"] / d["cabs30"]
            d["idio"] = d["r0"] - d["mret"]
            d["r3p"] = c / c.shift(3) - 1
            d["r10p"] = c / c.shift(10) - 1
            d["vol20"] = d["r0"].rolling(20).std()
            d["pos"] = np.arange(len(d))
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    drift = D["r1"].mean()
    D["x1"] = D["r1"] - drift
    D["day"] = D["ts"].dt.floor("D")
    out = {}
    out["n_rows_drift"] = pd.Series({"rows": len(D), "drift_bps": drift * 1e4, "sd_r1": D["r1"].std()})

    def summ(g):
        g = g.dropna(subset=["x1"])
        bd = g.groupby("day")["x1"].sum()
        n = len(g)
        t = bd.mean() / (bd.std() / np.sqrt(len(bd))) if len(bd) > 2 else np.nan
        return pd.Series({"n": n, "days": len(bd), "mean_x1_bps": g["x1"].mean() * 1e4, "t_day": t})

    # market z buckets
    D["mzq"] = pd.cut(D["mz"], [-np.inf, -2, -1, -0.5, 0, 0.5, 1, 2, np.inf])
    out["by_market_z"] = D.groupby("mzq", observed=True).apply(summ)
    # by regime x market down
    D["reg"] = D["trend"].astype(str) + "_" + D["agit"].astype(str)
    out["by_regime_all"] = D.groupby("reg").apply(summ)
    out["by_regime_mkt_down_deep"] = D[D["mz"] < -1].groupby("reg").apply(summ)
    out["by_regime_mkt_up_big"] = D[D["mz"] > 1].groupby("reg").apply(summ)
    # coin own z buckets
    D["czq"] = pd.cut(D["cz"], [-np.inf, -2, -1, 0, 1, 2, np.inf])
    out["by_coin_z"] = D.groupby("czq", observed=True).apply(summ)
    # idiosyncratic move buckets (coin vs market)
    D["iq"] = pd.qcut(D["idio"], 5)
    out["by_idio_quint"] = D.groupby("iq", observed=True).apply(summ)
    out["weekday"] = D.groupby(D["ts"].dt.dayofweek).apply(summ)
    D["vq"] = pd.qcut(D["vol20"], 4)
    out["by_vol20_q"] = D.groupby("vq", observed=True).apply(summ)
    # 10-day past return quintiles, 5-day forward non-overlapping
    g5 = D[D["pos"] % 5 == 0].copy()
    g5["x5"] = g5["r5"] - D["r5"][D["pos"] % 5 == 0].mean()
    g5["q10"] = pd.qcut(g5["r10p"], 5)
    def s5(g):
        g = g.dropna(subset=["x5"])
        return pd.Series({"n": len(g), "mean_x5_pct": g["x5"].mean()*100,
                          "t": g["x5"].mean()/(g["x5"].std()/np.sqrt(len(g)))})
    out["r10p_q_fwd5"] = g5.groupby("q10", observed=True).apply(s5)
    out["r10p_q_fwd5_by_agit"] = g5.groupby(["agit", "q10"], observed=True).apply(s5)
    out["by_window"] = D.groupby("win").apply(summ)
    return out
