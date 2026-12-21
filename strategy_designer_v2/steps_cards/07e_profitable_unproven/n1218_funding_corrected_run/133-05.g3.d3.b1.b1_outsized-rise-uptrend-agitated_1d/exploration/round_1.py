def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    # per-coin mean daily return over all windows
    coin_mean = {}
    for c, ws in data["bars"].items():
        rs = []
        for w, b in ws.items():
            r = b["close"].shift(-1) / b["close"] - 1
            rs.append(r.dropna())
        coin_mean[c] = pd.concat(rs).mean()
    for c, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True).copy()
            b["ret1"] = b["close"].shift(-1) / b["close"] - 1
            b["pos"] = b["postRebalance_current_allocation"].fillna(0)
            b["bk"] = b["postRebalance_total_value"].shift(-1) / b["postRebalance_total_value"] - 1
            b["ret20"] = b["close"] / b["close"].shift(20) - 1
            for h in (5, 10, 20):
                b["f%d" % h] = b["close"].shift(-h) / b["close"] - 1
            b["coin"] = c; b["win"] = w; b["i"] = np.arange(len(b))
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["drift"] = b["pos"] * coin_mean[c]
            rows.append(b)
    d = pd.concat(rows, ignore_index=True)
    a = d[(d["regime_agitation"] == "agitated") & d["ret1"].notna()].copy()
    a["gain"] = a["pos"] * a["ret1"]
    out["by coin"] = a.groupby("coin").agg(days=("gain", "size"), mean_gain_bps=("gain", lambda x: x.mean()*1e4),
        sum_gain=("gain", "sum"), mean_pos=("pos", "mean"), coin_ret_bps=("ret1", lambda x: x.mean()*1e4))
    out["by window"] = a.groupby("win").agg(days=("gain", "size"), sum_gain=("gain", "sum"), mean_pos=("pos", "mean"),
        coin_ret_bps=("ret1", lambda x: x.mean()*1e4))
    out["by trend"] = a.groupby("regime_trend").agg(days=("gain", "size"), sum_gain=("gain", "sum"),
        mean_gain_bps=("gain", lambda x: x.mean()*1e4), mean_pos=("pos", "mean"), coin_ret_bps=("ret1", lambda x: x.mean()*1e4))
    a["inpos"] = a["pos"] > 0
    out["in vs out of position"] = a.groupby("inpos").agg(days=("gain", "size"), coin_ret_bps=("ret1", lambda x: x.mean()*1e4),
        t=("ret1", lambda x: x.mean()/x.std()*np.sqrt(len(x))))
    out["total gain, drift part, timing"] = pd.Series({"total_mean_bps": a["gain"].mean()*1e4,
        "drift_mean_bps": a["drift"].mean()*1e4, "timing_bps": (a["gain"]-a["drift"]).mean()*1e4})
    # forward returns on grid, agitated, ret20 >0 vs <=0, forecast buckets
    for h in (5, 10, 20):
        g = d[(d["i"] % h == 0) & (d["regime_agitation"] == "agitated") & d["f%d" % h].notna() & d["ret20"].notna()].copy()
        g["ex"] = g["f%d" % h] - g["coin"].map(coin_mean) * h
        g["state"] = np.where(g["ret20"] <= 0, "ret20<=0", np.where(g["forecast"] > 0, "ret20>0 fc>0", "ret20>0 fc=0"))
        out["fwd %dd excess by state" % h] = g.groupby("state")["ex"].agg(n="size", mean="mean",
            t=lambda x: x.mean()/x.std()*np.sqrt(len(x)))
        g["r20q"] = pd.qcut(g["ret20"], 4, labels=False, duplicates="drop")
        out["fwd %dd excess by ret20 quartile" % h] = g.groupby("r20q").agg(n=("ex", "size"), r20=("ret20", "mean"),
            mean=("ex", "mean"), t=("ex", lambda x: x.mean()/x.std()*np.sqrt(len(x))))
    # trades concentration
    tr = []
    for c, ws in data["trades"].items():
        for w, t in ws.items():
            t = t.copy(); t["coin"] = c; tr.append(t)
    T = pd.concat(tr, ignore_index=True)
    p = T["net_profit_loss_percent"].sort_values(ascending=False)
    out["trades"] = pd.Series({"n": len(p), "sum": p.sum(), "top5": p.head(5).sum(), "top10": p.head(10).sum(),
        "win_share": (p > 0).mean(), "median": p.median()})
    out["by year"] = a.groupby("year").agg(days=("gain", "size"), sum_gain=("gain", "sum"),
        coin_ret_bps=("ret1", lambda x: x.mean()*1e4))
    return out
