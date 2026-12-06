def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c / c.shift(1) - 1
            mar = r1.abs().rolling(20, min_periods=20).mean()
            b["scaled"] = r1 / mar
            b["r1"] = r1
            b["nxt"] = c.shift(-1) / c - 1
            b["nxt2"] = c.shift(-2) / c - 1
            b["nxt3"] = c.shift(-3) / c - 1
            b["nxt5"] = c.shift(-5) / c - 1
            b["pos"] = b["postRebalance_current_allocation"].astype(float)
            b["prev"] = b["previous_allocation"].astype(float)
            b["turn"] = (b["pos"] - b["prev"]).abs()
            v = b["postRebalance_total_value"].astype(float)
            b["book_nxt"] = v.shift(-1) / v - 1
            b["inreg"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            b["coin"] = coin; b["win"] = w
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    drift = B.groupby("coin")["nxt"].mean()
    B["ex"] = B["nxt"] - B["coin"].map(drift)
    R = B[B["inreg"] & B["nxt"].notna()].copy()
    out = {}
    def summ(g):
        n = len(g); m = g["nxt"].mean(); s = g["nxt"].std()
        return pd.Series({"n": n, "mean_nxt_%": 100*m, "t": m/(s/np.sqrt(n)) if n > 1 else np.nan,
                          "mean_ex_%": 100*g["ex"].mean(), "mean_nxt3_%": 100*g["nxt3"].mean(),
                          "mean_pos": g["pos"].mean(), "mean_turn": g["turn"].mean(),
                          "book_nxt_%": 100*g["book_nxt"].mean()})
    R["fb"] = pd.cut(R["forecast"], [-0.01, 0.0001, 3, 8, 15, 19.99, 20.01],
                     labels=["0", "0-3", "3-8", "8-15", "15-20", "20"])
    out["by_forecast_bucket"] = R.groupby("fb", observed=True).apply(summ)
    R["sb"] = pd.cut(R["scaled"], [-50, -3, -2, -1.5, -1, -0.5, 0, 0.5, 1, 2, 50])
    out["by_scaled_ret"] = R.groupby("sb", observed=True).apply(summ)
    # book vs holding on regime days
    out["book_vs_hold_regime_bars"] = pd.Series({
        "book_mean_%": 100*R["book_nxt"].mean(), "book_sd_%": 100*R["book_nxt"].std(),
        "hold_mean_%": 100*R["nxt"].mean(), "hold_sd_%": 100*R["nxt"].std(),
        "share_in_pos": (R["pos"] > 0).mean(), "mean_turn": R["turn"].mean(),
        "gross_pos_x_nxt_%": 100*(R["pos"]*R["nxt"]).mean(),
        "fee_est_%": 100*(R["turn"]*0.00135).mean(),
        "hold_nxt_when_flat_%": 100*R.loc[R["pos"] == 0, "nxt"].mean(),
        "hold_nxt_when_long_%": 100*R.loc[R["pos"] > 0, "nxt"].mean()})
    out["by_window"] = R.groupby("win").apply(lambda g: pd.Series({
        "n": len(g), "book_%": 100*g["book_nxt"].mean(), "hold_%": 100*g["nxt"].mean(),
        "long_nxt_%": 100*g.loc[g["pos"] > 0, "nxt"].mean()}))
    # previous day context: deep fall after a prior fall (two-day)
    R["r_prev"] = R.groupby(["coin", "win"])["r1"].shift(1)
    return out
