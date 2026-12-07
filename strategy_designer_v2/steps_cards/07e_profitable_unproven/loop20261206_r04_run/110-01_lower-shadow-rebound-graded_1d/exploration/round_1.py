def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True).copy()
            b["ret1"] = b["close"].shift(-1) / b["close"] - 1
            for h in (1, 3, 5, 10):
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["pos"] = b["postRebalance_current_allocation"]
            b["gain"] = b["pos"] * b["ret1"]
            rng = (b["high"] - b["low"])
            b["rng20"] = rng.rolling(20).mean()
            b["shadow"] = (b[["open", "close"]].min(axis=1) - b["low"]) / b["rng20"]
            b["upshadow"] = (b["high"] - b[["open", "close"]].max(axis=1)) / b["rng20"]
            b["clpos"] = (b["close"] - b["low"]) / rng.replace(0, np.nan)
            b["body"] = (b["close"] - b["open"]) / b["rng20"]
            b["r1"] = b["close"].pct_change()
            b["r5"] = b["close"] / b["close"].shift(5) - 1
            b["r20"] = b["close"] / b["close"].shift(20) - 1
            b["vol20"] = b["r1"].rolling(20).std()
            b["fc"] = b["forecast"]
            b["reg"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            b["coin"] = coin; b["w"] = w; b["i"] = np.arange(len(b))
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b)
    a = pd.concat(rows, ignore_index=True)
    # drift per coin over all windows (daily)
    drift = a.groupby("coin")["ret1"].mean()
    a["drift"] = a["coin"].map(drift)
    r = a[a["reg"] & a["ret1"].notna()].copy()
    out = {}
    out["regime coin-days"] = len(r)
    out["mean pos in regime"] = r["pos"].mean()
    out["share pos>0"] = (r["pos"] > 0).mean()
    r["mkt"] = r["pos"] * r["drift"]
    r["timing"] = r["gain"] - r["mkt"]
    day = r.groupby("timestamp").agg(gain=("gain", "mean"), mkt=("mkt", "mean"), hold=("ret1", "mean"), timing=("timing", "mean"))
    out["book day decomposition (mean bps, t)"] = pd.DataFrame({
        "mean_bps": day.mean() * 1e4,
        "t": day.mean() / (day.std() / np.sqrt(len(day)))})
    out["n days"] = len(day)
    # by coin
    out["by coin"] = r.groupby("coin").agg(n=("gain", "size"), gain_bps=("gain", lambda x: x.mean() * 1e4),
                                         hold_bps=("ret1", lambda x: x.mean() * 1e4), pos=("pos", "mean"),
                                         sum_gain=("gain", "sum"))
    out["by year"] = r.groupby("year").agg(n=("gain", "size"), gain_bps=("gain", lambda x: x.mean() * 1e4),
                                         hold_bps=("ret1", lambda x: x.mean() * 1e4), sum_gain=("gain", "sum"))
    out["by window"] = r.groupby("w").agg(n=("gain", "size"), gain_bps=("gain", lambda x: x.mean() * 1e4),
                                        hold_bps=("ret1", lambda x: x.mean() * 1e4), sum_gain=("gain", "sum"))
    # top days concentration
    g = r["gain"].sort_values(ascending=False)
    out["sum gain all / top10 / top30"] = f"{g.sum():.3f} / {g.head(10).sum():.3f} / {g.head(30).sum():.3f}"
    # pos vs vol: correlation of pos with next return; quintiles of pos
    r["posq"] = pd.qcut(r["pos"].rank(method="first"), 5, labels=False)
    out["by pos quintile"] = r.groupby("posq").agg(pos=("pos", "mean"), vol20=("vol20", "mean"),
                                                 ret1_bps=("ret1", lambda x: x.mean() * 1e4),
                                                 f3=("f3", "mean"), gain_bps=("gain", lambda x: x.mean() * 1e4))
    # features vs forward returns (grid h=3 per window)
    gr = r[r["i"] % 3 == 0].dropna(subset=["f3"]).copy()
    res = {}
    for f in ["shadow", "upshadow", "clpos", "body", "r1", "r5", "r20", "vol20", "fc", "pos"]:
        for h in ("f1", "f3", "f5", "f10"):
            x = r[r["i"] % int(h[1:]) == 0].dropna(subset=[f, h])
            if len(x) > 30:
                rho, p = stats.spearmanr(x[f], x[h])
                res[(f, h)] = (round(rho, 3), len(x))
    out["spearman feature vs fwd (grid)"] = pd.Series({f"{k[0]}|{k[1]}": f"{v[0]} n={v[1]}" for k, v in res.items()})
    # shadow quintile on 3-day grid
    gr["shq"] = pd.qcut(gr["shadow"].rank(method="first"), 5, labels=False)
    out["shadow quintile f3"] = gr.groupby("shq").agg(shadow=("shadow", "mean"), f1=("f1", "mean"), f3=("f3", "mean"), f10=("f10", "mean"), n=("f3", "size"))
    gr["r5q"] = pd.qcut(gr["r5"].rank(method="first"), 5, labels=False)
    out["r5 quintile f3"] = gr.groupby("r5q").agg(r5=("r5", "mean"), f3=("f3", "mean"), f10=("f10", "mean"), n=("f3", "size"))
    return out
