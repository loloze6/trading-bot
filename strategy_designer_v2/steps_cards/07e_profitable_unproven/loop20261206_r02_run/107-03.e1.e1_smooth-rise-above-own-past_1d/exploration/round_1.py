def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]; days = data["days"]
    # 1. book daily returns on regime days vs holding, per coin and window
    rows = []
    for c in bars:
        for w, b in bars[c].items():
            b = b.copy()
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["pos"] = b["postRebalance_current_allocation"].fillna(0)
            b["cret"] = b["close"].shift(-1) / b["close"] - 1
            b["bret"] = b["postRebalance_total_value"].shift(-1) / b["postRebalance_total_value"] - 1
            # forecast components
            s = b.get("debug_info.components.steady_climb.post_pipeline_value")
            u = b.get("debug_info.components.usual_level.post_pipeline_value")
            b["s"] = s; b["u"] = u
            # up-day share over 20 days, 20d return / 20d vol
            r1 = b["close"].pct_change()
            b["upshare20"] = (r1 > 0).rolling(20).mean()
            b["ret20"] = b["close"] / b["close"].shift(20) - 1
            b["vsr"] = b["ret20"] / (r1.rolling(20).std() * np.sqrt(20))
            b["f3"] = b["close"].shift(-3) / b["close"] - 1
            b["pos_idx"] = np.arange(len(b))
            b["coin"] = c; b["win"] = w
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    R = B[B["inreg"]].dropna(subset=["cret", "bret"])
    out["regime bars, mean pos, mean coin ret bps, mean book ret bps"] = pd.Series({
        "n": len(R), "mean_pos": R["pos"].mean(),
        "coin_ret_bps": R["cret"].mean() * 1e4, "book_ret_bps": R["bret"].mean() * 1e4,
        "share_pos>0": (R["pos"] > 0).mean(),
        "forecast_mean": R["forecast"].mean(), "forecast_std": R["forecast"].std(),
        "u_mean": R["u"].mean(), "s_mean": R["s"].mean()})
    # all-window coin mean daily return per coin
    allmean = B.dropna(subset=["cret"]).groupby("coin")["cret"].mean()
    R = R.assign(drift=R["coin"].map(allmean))
    R = R.assign(mkt=R["pos"] * R["drift"], timing=R["pos"] * (R["cret"] - R["drift"]))
    out["decomposition bps per coin-day"] = pd.Series({
        "gross pos*ret": (R["pos"] * R["cret"]).mean() * 1e4,
        "market part": R["mkt"].mean() * 1e4, "timing part": R["timing"].mean() * 1e4,
        "timing t": stats.ttest_1samp(R["timing"], 0).statistic})
    out["by coin"] = R.groupby("coin").agg(n=("cret", "size"), coin_bps=("cret", lambda x: x.mean() * 1e4),
                                           book_bps=("bret", lambda x: x.mean() * 1e4),
                                           drift_bps=("drift", lambda x: x.mean() * 1e4))
    R["year"] = pd.to_datetime(R["timestamp"]).dt.year
    out["by year"] = R.groupby("year").agg(n=("cret", "size"), coin_bps=("cret", lambda x: x.mean() * 1e4),
                                           book_bps=("bret", lambda x: x.mean() * 1e4))
    # forecast deciles on 3-day grid in regime: forward 3d excess
    G = B[(B["pos_idx"] % 3 == 0) & B["inreg"]].dropna(subset=["f3"]).copy()
    m3 = B[B["pos_idx"] % 3 == 0].dropna(subset=["f3"]).groupby("coin")["f3"].mean()
    G["ex3"] = G["f3"] - G["coin"].map(m3)
    G["fpos"] = G["forecast"] > G["forecast"].min() + 1e-9
    out["forecast describe"] = G["forecast"].describe()
    for col in ["forecast", "vsr", "upshare20", "ret20"]:
        g = G.dropna(subset=[col])
        q = pd.qcut(g[col].rank(method="first"), 4, labels=False)
        out[f"ex3 by {col} quartile"] = g.groupby(q).agg(n=("ex3", "size"), mean_ex3_pct=("ex3", lambda x: x.mean() * 100),
                                                     mean_f3_pct=("f3", lambda x: x.mean() * 100),
                                                     xmean=(col, "mean"))
        out[f"slope t ex3~{col}"] = float(stats.linregress(g[col], g["ex3"]).slope / stats.linregress(g[col], g["ex3"]).stderr)
    # upshare controlling ret20: residual
    g = G.dropna(subset=["upshare20", "ret20"])
    X = np.column_stack([np.ones(len(g)), g["upshare20"], g["ret20"]])
    beta, *_ = np.linalg.lstsq(X, g["ex3"].values, rcond=None)
    res = g["ex3"].values - X @ beta
    cov = np.linalg.inv(X.T @ X) * res.var(ddof=3)
    out["ex3 ~ upshare + ret20: t"] = pd.Series(beta / np.sqrt(np.diag(cov)), index=["c", "upshare", "ret20"])
    out["regime 3d grid: mean ex3 pct, t, n"] = pd.Series({"mean": G["ex3"].mean() * 100,
                                                          "t": stats.ttest_1samp(G["ex3"], 0).statistic, "n": len(G)})
    return out
