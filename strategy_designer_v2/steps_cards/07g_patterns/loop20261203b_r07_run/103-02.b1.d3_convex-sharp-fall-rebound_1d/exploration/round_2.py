def explore(data):
    import pandas as pd, numpy as np
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"]; r = c.pct_change()
            sd = r.rolling(60, min_periods=20).std()
            v = b["volume"]
            d = pd.DataFrame({
                "coin": coin, "win": w,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "r1": r, "z1": r / sd,
                "clv": (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan),
                "rng": (b["high"] - b["low"]) / c.shift(1) / sd,
                "vr": v / v.rolling(30, min_periods=10).median(),
                "dd20": (c / c.rolling(20, min_periods=10).max() - 1) / sd,
                "up20": (c / c.rolling(20, min_periods=10).min() - 1) / sd,
                "lowdist": (b["low"] / c.shift(1) - 1) / sd,
                "nxt": c.shift(-1) / c - 1,
                "tr": b["regime_trend"], "ag": b["regime_agitation"],
                "pos": b["postRebalance_current_allocation"],
                "fc": b["forecast"],
            })
            rows.append(d)
    df = pd.concat(rows, ignore_index=True)
    drift = df.groupby("coin")["nxt"].mean()
    df["ex"] = df["nxt"] - df["coin"].map(drift)
    ca = df[(df.tr == "choppy") & (df.ag == "agitated")].dropna(subset=["ex", "z1"]).copy()

    def tday(g):
        m = g["ex"].mean()
        dev = (g["ex"] - m).groupby(g["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / len(g) if len(g) > 1 else np.nan
        return pd.Series({"n": len(g), "days": g["day"].nunique(),
                          "mean_ex_%": 100 * m, "t_day": m / se if se else np.nan,
                          "hit": (g["nxt"] > 0).mean()})
    out = {}
    ca["q_clv_all"] = pd.qcut(ca["clv"], 4, labels=False)
    out["ca_all_by_clv"] = ca.groupby("q_clv_all").apply(tday)
    dn = ca[ca.z1 < 0].copy()
    dn["q_vr"] = pd.qcut(dn["vr"], 3, labels=False)
    out["ca_down_by_volratio"] = dn.groupby("q_vr").apply(tday).join(dn.groupby("q_vr")["vr"].mean())
    dn["q_low"] = pd.qcut(dn["lowdist"], 3, labels=False)
    out["ca_down_by_lowdist"] = dn.groupby("q_low").apply(tday)
    dn["q_z1"] = pd.qcut(dn["z1"], 3, labels=False)
    dn["vr_hi"] = (dn["vr"] > dn["vr"].median()).astype(int)
    out["ca_down_z1_x_vol"] = dn.groupby(["q_z1", "vr_hi"]).apply(tday)
    ca["q_dd"] = pd.qcut(ca["dd20"], 5, labels=False)
    out["ca_by_dd20"] = ca.groupby("q_dd").apply(tday).join(ca.groupby("q_dd")["dd20"].mean())
    ca["q_up"] = pd.qcut(ca["up20"], 5, labels=False)
    out["ca_by_up20"] = ca.groupby("q_up").apply(tday)
    ca["pos_q"] = pd.cut(ca["pos"].fillna(0), [-1, 1e-9, 0.3, 0.8, 10], labels=False)
    out["ca_by_position"] = ca.groupby("pos_q").apply(tday).join(ca.groupby("pos_q")["pos"].mean())
    # book daily
    bd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            bd.append(d.assign(coin=coin, win=w))
    bd = pd.concat(bd)
    book = bd.groupby(["win", "day"])["book_return"].mean().dropna()
    nz = book[book != 0]
    out["book_days"] = pd.Series({"days": len(book), "nonzero": len(nz),
        "mean_bps": 1e4 * nz.mean(), "top10_share_of_sum": nz.nlargest(10).sum() / nz.sum(),
        "bottom10_sum_%": 100 * nz.nsmallest(10).sum(), "sum_%": 100 * nz.sum()})
    return out
