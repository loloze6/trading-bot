def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"]
            r = c.pct_change()
            sd = r.rolling(60, min_periods=20).std()
            d = pd.DataFrame({
                "coin": coin, "win": w,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "r1": r, "z1": r / sd,
                "z3": (c / c.shift(3) - 1) / (sd * np.sqrt(3)),
                "z5": (c / c.shift(5) - 1) / (sd * np.sqrt(5)),
                "clv": (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan),
                "rng": (b["high"] - b["low"]) / c.shift(1) / sd,
                "nxt": c.shift(-1) / c - 1,
                "nxt3": c.shift(-3) / c - 1,
                "tr": b["regime_trend"], "ag": b["regime_agitation"],
                "pos": b["postRebalance_current_allocation"],
            })
            rows.append(d)
    df = pd.concat(rows, ignore_index=True)
    drift = df.groupby("coin")["nxt"].mean()
    df["ex"] = df["nxt"] - df["coin"].map(drift)
    df["reg"] = df["tr"] + " " + df["ag"]
    ca = df[(df.tr == "choppy") & (df.ag == "agitated")].dropna(subset=["ex", "z1"]).copy()
    oth = df[~((df.tr == "choppy") & (df.ag == "agitated"))].dropna(subset=["ex", "z1"]).copy()

    def tday(g):
        s = g.groupby("day")["ex"].sum()
        n = g.groupby("day").size()
        m = g["ex"].mean()
        dev = (g["ex"] - m).groupby(g["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / len(g) if len(g) > 1 else np.nan
        return pd.Series({"n": len(g), "days": g["day"].nunique(),
                          "mean_ex_%": 100 * m, "t_day": m / se if se else np.nan,
                          "hit": (g["nxt"] > 0).mean()})

    out = {}
    out["n_rows"] = pd.Series({"ca": len(ca), "other": len(oth)})
    ca["q_z1"] = pd.qcut(ca["z1"], 6, labels=False)
    out["ca_by_z1_sextile"] = ca.groupby("q_z1").apply(tday).join(ca.groupby("q_z1")["z1"].mean().rename("z1"))
    oth["q_z1"] = pd.qcut(oth["z1"], 6, labels=False)
    out["other_by_z1_sextile"] = oth.groupby("q_z1").apply(tday).join(oth.groupby("q_z1")["z1"].mean().rename("z1"))
    dn = ca[ca.z1 < 0].copy()
    dn["q_clv"] = pd.qcut(dn["clv"], 3, labels=False)
    out["ca_down_by_clv"] = dn.groupby("q_clv").apply(tday)
    ca["q_z3"] = pd.qcut(ca["z3"], 5, labels=False)
    out["ca_by_z3"] = ca.groupby("q_z3").apply(tday)
    ca["q_z5"] = pd.qcut(ca["z5"], 5, labels=False)
    out["ca_by_z5"] = ca.groupby("q_z5").apply(tday)
    ca["q_rng"] = pd.qcut(ca["rng"], 5, labels=False)
    out["ca_by_range"] = ca.groupby("q_rng").apply(tday)
    up = ca[ca.z1 > 0].copy()
    up["q_clv"] = pd.qcut(up["clv"], 3, labels=False)
    out["ca_up_by_clv"] = up.groupby("q_clv").apply(tday)
    out["ca_by_weekday"] = ca.groupby("wd").apply(tday)
    out["ca_by_coin"] = ca.groupby("coin").apply(tday)
    out["ca_by_window"] = ca.groupby("win").apply(tday)
    # 3-day forward non-overlapping on grid
    g3 = df.copy()
    g3["pos_in_win"] = g3.groupby(["coin", "win"]).cumcount()
    g3 = g3[(g3.pos_in_win % 3 == 0) & (g3.tr == "choppy") & (g3.ag == "agitated")].dropna(subset=["nxt3", "z3"])
    d3 = g3.groupby("coin")["nxt3"].transform("mean")
    g3["ex"] = g3["nxt3"] - df.groupby("coin")["nxt3"].mean().reindex(g3["coin"]).values
    g3["q"] = pd.qcut(g3["z3"], 4, labels=False)
    out["ca_3d_fwd_by_z3_grid"] = g3.groupby("q").apply(tday)
    return out
