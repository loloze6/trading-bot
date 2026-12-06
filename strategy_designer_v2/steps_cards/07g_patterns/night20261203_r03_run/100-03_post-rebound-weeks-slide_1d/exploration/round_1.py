def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]
            r1 = c.pct_change()
            sd30 = r1.rolling(30, min_periods=15).std()
            b["z1"] = r1 / sd30
            b["r5"] = c / c.shift(5) - 1
            b["r20"] = c / c.shift(20) - 1
            b["r5z"] = b["r5"] / (sd30 * np.sqrt(5))
            b["r20z"] = b["r20"] / (sd30 * np.sqrt(20))
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            b["clv"] = (b["close"] - b["low"]) / rng
            b["rngz"] = (rng / c) / sd30
            b["volz"] = np.log(b["volume"].replace(0, np.nan)) - np.log(b["volume"].replace(0, np.nan)).rolling(30, min_periods=15).mean()
            hh = b["high"].rolling(20, min_periods=10).max()
            b["dhigh"] = (c / hh - 1) / sd30
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            for h in (5, 10, 20):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["pnl"] = b["postRebalance_current_allocation"] * (c.shift(-1) / c - 1)
            rows.append(b)
    d = pd.concat(rows, ignore_index=True)
    out["rc share bars"] = d["rc"].mean()
    out["n rc bars by coin"] = d[d.rc].groupby("coin").size()
    # drift per coin over all windows (grid)
    res = []
    for h in (5, 10, 20):
        g = d[(d.pos % h == 0) & d[f"f{h}"].notna()]
        drift = g.groupby("coin")[f"f{h}"].mean()
        gr = g[g.rc].copy()
        gr["ex"] = -(gr[f"f{h}"] - gr["coin"].map(drift))  # short excess
        for var in ["z1", "r5z", "r20z", "clv", "rngz", "volz", "dhigh"]:
            x = gr.dropna(subset=[var, "ex"])
            if len(x) < 40: continue
            q = pd.qcut(x[var], 4, labels=False, duplicates="drop")
            m = x.groupby(q)["ex"].agg(["mean", "count"])
            rho, p = stats.spearmanr(x[var], x["ex"])
            res.append({"h": h, "var": var, "n": len(x), "q0": m["mean"].iloc[0], "q1": m["mean"].iloc[1],
                        "q2": m["mean"].iloc[2], "q3": m["mean"].iloc[-1], "rho": rho, "p": p})
        if h == 10:
            out["short excess 10d by weekday (rc)"] = gr.groupby("wd")["ex"].agg(["mean", "count"])
        out[f"rc short excess all h{h}"] = pd.Series({"mean": gr["ex"].mean(), "n": len(gr),
                                                      "t": gr["ex"].mean() / gr["ex"].std() * np.sqrt(len(gr))})
    out["quartiles of situation vs short excess (rc)"] = pd.DataFrame(res).round(4)
    # book pnl by window and by coin
    x = d[d.rc]
    out["book pnl by coin (rc)"] = x.groupby("coin")["pnl"].agg(["mean", "count"])
    out["book pnl by year"] = x.groupby(pd.to_datetime(x["timestamp"]).dt.year)["pnl"].agg(["mean", "count"])
    # rc daily returns by agitation of 30d sd quantile
    x = x.copy()
    x["sdq"] = pd.qcut(x["z1"].abs(), 4, labels=False, duplicates="drop")
    return out
