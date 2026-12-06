def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy().reset_index(drop=True)
            b["coin"] = coin; b["win"] = w
            rng = b["high"] - b["low"]
            b["rr"] = rng / rng.rolling(20).mean()
            b["clv"] = (b["close"] - b["low"]) / rng.replace(0, np.nan)
            b["r1"] = b["close"].pct_change()
            b["r5"] = b["close"] / b["close"].shift(5) - 1
            b["r20"] = b["close"] / b["close"].shift(20) - 1
            b["vr"] = b["volume"] / b["volume"].rolling(20).mean()
            b["gap_hi20"] = b["close"] / b["high"].rolling(20).max() - 1
            for h in (1, 2, 5):
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["pos"] = np.arange(len(b))
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    for h in (1, 2, 5):
        g = B[B["pos"] % h == 0]
        mu = g.groupby("coin")[f"f{h}"].mean()
        B[f"x{h}"] = B[f"f{h}"] - B["coin"].map(mu)
    cc = (B["regime_trend"] == "choppy") & (B["regime_agitation"] == "calm")
    C = B[cc]
    def tday(s, d):
        df = pd.DataFrame({"v": s.values, "d": d.values}).dropna()
        if len(df) < 5: return np.nan
        m = df["v"].mean()
        dev = (df["v"] - m).groupby(df["d"]).sum()
        se = np.sqrt((dev ** 2).sum()) / len(df)
        return m / se if se > 0 else np.nan
    def binned(col, h, q=5, sub=None):
        D = C if sub is None else sub
        G = D[D["pos"] % h == 0].dropna(subset=[col, f"x{h}"])
        G = G.assign(bin=pd.qcut(G[col], q, labels=False, duplicates="drop"))
        res = G.groupby("bin").apply(lambda z: pd.Series({
            "lo": z[col].min(), "hi": z[col].max(), "n": len(z),
            "mean_x": z[f"x{h}"].mean() * 100, "t": tday(z[f"x{h}"], z["day"])}))
        sl = stats.spearmanr(G[col], G[f"x{h}"])
        res.loc["spearman", "mean_x"] = sl.correlation; res.loc["spearman", "t"] = sl.pvalue
        return res
    out["n_cc_bars"] = int(cc.sum())
    for col in ["rr", "clv", "r1", "r5", "r20", "vr", "gap_hi20"]:
        out[f"{col}_x2"] = binned(col, 2)
    out["rr_x5"] = binned("rr", 5)
    out["r20_x5"] = binned("r20", 5)
    out["gap_hi20_x5"] = binned("gap_hi20", 5)
    wide = C[C["rr"] > C["rr"].median()]
    out["clv_x2_wide"] = binned("clv", 2, 3, wide)
    out["r1_x2_wide"] = binned("r1", 2, 3, wide)
    G1 = C.dropna(subset=["x1"])
    out["weekday_x1"] = G1.groupby("wd").apply(lambda z: pd.Series({"n": len(z), "mean_x": z["x1"].mean()*100, "t": tday(z["x1"], z["day"])}))
    G2 = C[C["pos"] % 2 == 0].dropna(subset=["x2"])
    out["year_x2"] = G2.groupby("yr").apply(lambda z: pd.Series({"n": len(z), "mean_x": z["x2"].mean()*100, "t": tday(z["x2"], z["day"])}))
    out["coin_x2"] = G2.groupby("coin").apply(lambda z: pd.Series({"n": len(z), "mean_x": z["x2"].mean()*100, "t": tday(z["x2"], z["day"])}))
    # book: largest gains/losses
    held = C[C["postRebalance_current_allocation"].abs() > 0]
    hp = held.assign(g=held["postRebalance_current_allocation"] * held["f1"])
    hp = hp.dropna(subset=["g"])
    q = hp["g"].quantile([0.05, 0.95])
    out["book_extremes_feats"] = pd.DataFrame({
        "worst5": hp[hp["g"] <= q.iloc[0]][["rr", "clv", "r1", "r5", "r20", "vr"]].mean(),
        "best5": hp[hp["g"] >= q.iloc[1]][["rr", "clv", "r1", "r5", "r20", "vr"]].mean(),
        "all_held": hp[["rr", "clv", "r1", "r5", "r20", "vr"]].mean()})
    return out
