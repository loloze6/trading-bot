def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.copy()
            b["ts"] = pd.to_datetime(b["timestamp"])
            b["day"] = b["ts"].dt.floor("D")
            b["dret"] = b["close"].pct_change()
            sd = b["dret"].rolling(30).std()
            b["sd"] = sd
            b["z"] = b["dret"] / sd
            for h in (1, 3, 5, 10):
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["r5z"] = (b["close"] / b["close"].shift(5) - 1) / (sd * np.sqrt(5))
            b["r10z"] = (b["close"] / b["close"].shift(10) - 1) / (sd * np.sqrt(10))
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["pos"] = b["postRebalance_current_allocation"]
            b["coin"] = coin; b["win"] = w
            b["pos_i"] = np.arange(len(b))
            rows.append(b)
    B = pd.concat(rows)
    res = {}
    for h in (1, 3, 5, 10):
        g = B[B["pos_i"] % h == 0]
        drift = g.groupby("coin")[f"f{h}"].mean()
        G = g[g["inreg"] & g[f"f{h}"].notna() & g["z"].notna()].copy()
        G["ex"] = G[f"f{h}"] - G["coin"].map(drift)
        for var in ("z", "r5z", "r10z"):
            G2 = G[G[var].notna()]
            s = stats.linregress(G2[var], G2["ex"])
            res[(h, var)] = {"n": len(G2), "slope_bps": s.slope * 1e4, "t": s.slope / s.stderr,
                             "ex_pos_bps": G2.loc[G2[var] > 0, "ex"].mean() * 1e4,
                             "ex_neg_bps": G2.loc[G2[var] <= 0, "ex"].mean() * 1e4,
                             "ex_top_bps": G2.loc[G2[var] > G2[var].quantile(0.8), "ex"].mean() * 1e4}
    out["grid regressions in rising calm (excess over drift) by horizon, var"] = pd.DataFrame(res).T
    # all-bar (overlapping, descriptive) per coin: excess 10d after z>1.5 vs others
    d10 = B[B["pos_i"] % 10 == 0].groupby("coin")["f10"].mean()
    R = B[B["inreg"] & B["f10"].notna() & B["z"].notna()].copy()
    R["ex10"] = R["f10"] - R["coin"].map(d10)
    R["big"] = R["z"] > 1.5
    out["per coin: ex10 after big up day vs rest (overlapping)"] = R.groupby(["coin", "big"])["ex10"].agg(["count", "mean"]).unstack()
    # big days: count distinct days, mean ex10, t clustered by day
    bd = R[R["big"]].groupby("day")["ex10"].mean()
    out["big up days (z>1.5): days, mean ex10, t by day"] = pd.Series({"days": len(bd), "mean": bd.mean(), "t": stats.ttest_1samp(bd, 0).statistic})
    bd5 = R[R["big"]].groupby("day")["f5"].mean()
    out["big up days: mean raw f5, f3"] = pd.Series({"f5": bd5.mean(), "f3": R[R["big"]].groupby("day")["f3"].mean().mean()})
    # position vs z: does book size up after big days?
    R["zb"] = pd.cut(R["z"], [-np.inf, -0.5, 0.5, 1.5, np.inf])
    out["mean position and next-day return by z bucket"] = R.groupby("zb", observed=True).agg(n=("pos", "size"), pos=("pos", "mean"), f1_bps=("f1", lambda x: x.mean() * 1e4))
    # book vs vol-scaled hold: corr of position with sd
    out["corr pos vs 30d sd in regime"] = stats.spearmanr(R["pos"], R["sd"], nan_policy="omit")[0]
    return out
