def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]
            r1 = c.pct_change()
            sd20 = r1.rolling(20).std()
            df = pd.DataFrame({
                "coin": coin, "w": w,
                "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                "z1": r1 / sd20.shift(1),
                "cl": (c - l) / (h - l).replace(0, np.nan),
                "r5z": c.pct_change(5) / (sd20 * np.sqrt(5)),
                "r20z": c.pct_change(20) / (sd20 * np.sqrt(20)),
                "dhi20": c / h.rolling(20).max() - 1,
                "volr": b["volume"] / b["volume"].rolling(20).mean(),
                "rngz": ((h - l) / c) / ((h - l) / c).rolling(20).mean(),
                "sdratio": r1.rolling(5).std() / sd20,
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "pos": b["postRebalance_current_allocation"],
                "f2": c.shift(-2) / c - 1,
                "f5": c.shift(-5) / c - 1,
                "i": np.arange(len(b)),
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    # drift per coin over all windows (2-day grid)
    g2 = d[d["i"] % 2 == 0].dropna(subset=["f2"])
    drift = g2.groupby("coin")["f2"].mean()
    g2 = g2.assign(ex=-(g2["f2"] - g2["coin"].map(drift)))  # short-signed excess
    rc = g2[g2["rc"]]
    out = {"n_rc_cells": len(rc), "rc_mean_shortex_bps": rc["ex"].mean() * 1e4,
           "rc_t": stats.ttest_1samp(rc["ex"], 0).statistic}
    def tab(col, q=5):
        x = rc.dropna(subset=[col])
        bins = pd.qcut(x[col], q, duplicates="drop")
        t = x.groupby(bins, observed=True)["ex"].agg(["count", "mean", "std"])
        t["t"] = t["mean"] / (t["std"] / np.sqrt(t["count"]))
        t["mean_bps"] = t["mean"] * 1e4
        return t[["count", "mean_bps", "t"]]
    for col in ["z1", "cl", "r5z", "r20z", "dhi20", "volr", "rngz", "sdratio"]:
        out["short ex 2d by " + col] = tab(col)
    x = rc.groupby("wd")["ex"].agg(["count", "mean", "std"])
    x["t"] = x["mean"] / (x["std"] / np.sqrt(x["count"])); x["mean"] *= 1e4
    out["by weekday"] = x
    x = rc.groupby("w")["ex"].agg(["count", "mean"]); x["mean"] *= 1e4
    out["by window"] = x
    x = rc.groupby("coin")["ex"].agg(["count", "mean"]); x["mean"] *= 1e4
    out["by coin"] = x
    # 5-day grid
    g5 = d[d["i"] % 5 == 0].dropna(subset=["f5"])
    dr5 = g5.groupby("coin")["f5"].mean()
    g5 = g5.assign(ex=-(g5["f5"] - g5["coin"].map(dr5)))
    r5 = g5[g5["rc"]]
    for col in ["r20z", "dhi20", "r5z", "sdratio"]:
        xx = r5.dropna(subset=[col])
        t = xx.groupby(pd.qcut(xx[col], 4, duplicates="drop"), observed=True)["ex"].agg(["count", "mean", "std"])
        t["t"] = t["mean"] / (t["std"] / np.sqrt(t["count"])); t["mean"] *= 1e4
        out["5d short ex by " + col] = t
    return out
