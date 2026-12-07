def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            inr = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            grp = (inr != inr.shift()).cumsum()
            age = inr.groupby(grp).cumsum()
            bv = b["postRebalance_total_value"].astype(float)
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "inr": inr.values, "age": age.values,
                "alloc": b["postRebalance_current_allocation"].astype(float).values,
                "r1": (c.shift(-1) / c - 1).values,
                "r5": (c.shift(-5) / c - 1).values,
                "r10": (c.shift(-10) / c - 1).values,
                "r20": (c.shift(-20) / c - 1).values,
                "book1": (bv.shift(-1) / bv - 1).values,
                "past5": (c / c.shift(5) - 1).values,
                "past20": (c / c.shift(20) - 1).values,
                "dd60": (c / c.rolling(60, min_periods=20).max() - 1).values,
                "vol20": c.pct_change().rolling(20).std().values,
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    drift = d.groupby("coin")["r1"].mean()
    d["drift"] = d["coin"].map(drift)
    d["gain"] = d["alloc"] * d["r1"]
    d["driftpart"] = d["alloc"] * d["drift"]
    R = d[d["inr"] & d["r1"].notna()].copy()
    out = {}
    out["overall"] = pd.Series({
        "regime coin-days": len(R), "mean alloc": R["alloc"].mean(),
        "mean gain bps": R["gain"].mean() * 1e4, "mean drift part bps": R["driftpart"].mean() * 1e4,
        "mean book1 bps": R["book1"].mean() * 1e4, "mean coin r1 bps": R["r1"].mean() * 1e4,
        "t gain": stats.ttest_1samp(R["gain"], 0).statistic})
    def agg(g):
        return pd.Series({"n": len(g), "gain_bps": g["gain"].mean() * 1e4, "sum_gain": g["gain"].sum(),
                          "coin_r1_bps": g["r1"].mean() * 1e4, "drift_bps": g["driftpart"].mean() * 1e4,
                          "alloc": g["alloc"].mean()})
    out["by coin"] = R.groupby("coin").apply(agg)
    out["by window"] = R.groupby("win").apply(agg)
    out["by year"] = R.groupby("year").apply(agg)
    R["ageb"] = pd.cut(R["age"], [0, 10, 20, 40, 60, 100, 400])
    out["by age"] = R.groupby("ageb").apply(lambda g: pd.Series({
        "n": len(g), "gain_bps": g["gain"].mean() * 1e4, "r1_bps": g["r1"].mean() * 1e4,
        "r5": g["r5"].mean() * 100, "r10": g["r10"].mean() * 100, "r20": g["r20"].mean() * 100, "alloc": g["alloc"].mean()}))
    for col in ["past5", "past20", "dd60", "vol20"]:
        S = R.dropna(subset=[col]).copy()
        S["q"] = pd.qcut(S[col], 4, labels=False, duplicates="drop")
        out["by " + col + " quartile"] = S.groupby("q").apply(lambda g: pd.Series({
            "n": len(g), "lo": g[col].min(), "hi": g[col].max(), "gain_bps": g["gain"].mean() * 1e4,
            "r1_bps": g["r1"].mean() * 1e4, "r5": g["r5"].mean() * 100, "r10": g["r10"].mean() * 100}))
    # sum share from top days
    gs = R["gain"].sort_values(ascending=False)
    out["concentration"] = pd.Series({"total": gs.sum(), "top10 days": gs.head(10).sum(),
                                     "top20": gs.head(20).sum(), "without top20 mean bps": gs.iloc[20:].mean() * 1e4})
    # trades
    T = pd.concat([t.assign(coin=c) for c, ws in data["trades"].items() for t in ws.values()], ignore_index=True)
    p = T["net_profit_loss_percent"].astype(float).sort_values(ascending=False)
    out["trades"] = pd.Series({"n": len(p), "sum": p.sum(), "top5": p.head(5).sum(), "top10": p.head(10).sum(),
                               "median": p.median(), "win share": (p > 0).mean(),
                               "mean days": T["duration_minutes"].astype(float).mean() / 1440})
    return out
