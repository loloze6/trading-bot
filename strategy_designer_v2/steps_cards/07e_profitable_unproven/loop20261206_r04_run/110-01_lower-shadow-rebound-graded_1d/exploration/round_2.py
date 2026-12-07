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
            rng = (b["high"] - b["low"]) / b["close"]
            b["rngrel"] = rng / rng.rolling(20).mean()
            b["r1"] = b["close"].pct_change()
            b["vol5"] = b["r1"].rolling(5).std()
            b["vol20"] = b["r1"].rolling(20).std()
            b["vol60"] = b["r1"].rolling(60).std()
            b["vratio"] = b["vol5"] / b["vol20"]
            b["v20_60"] = b["vol20"] / b["vol60"]
            b["r10"] = b["close"] / b["close"].shift(10) - 1
            b["r20"] = b["close"] / b["close"].shift(20) - 1
            b["r20s"] = b["r20"] / (b["vol20"] * np.sqrt(20))
            b["hi20"] = (b["close"] / b["high"].rolling(20).max()) - 1
            b["reg"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            b["coin"] = coin; b["w"] = w; b["i"] = np.arange(len(b))
            rows.append(b)
    a = pd.concat(rows, ignore_index=True)
    drift = a.groupby("coin")["ret1"].mean()
    a["drift"] = a["coin"].map(drift)
    r = a[a["reg"] & a["ret1"].notna()].copy()
    out = {}
    # concentration: remove top 10 coin-days
    g = r.sort_values("gain", ascending=False)
    rest = g.iloc[10:]
    day = rest.groupby("timestamp").agg(gain=("gain", "mean"), hold=("ret1", "mean"))
    out["without top10 coin-days: day mean bps, t"] = pd.DataFrame({"mean_bps": day.mean()*1e4, "t": day.mean()/(day.std()/np.sqrt(len(day)))})
    out["top10 coin-days"] = g.head(10).groupby(["coin", "w"]).agg(n=("gain", "size"), gain=("gain", "sum"), ret1=("ret1", "mean"), pos=("pos", "mean"))
    # regime-wide: quintiles of features on h-grid, excess forward return (minus coin drift*h)
    res = {}
    for f in ["vol20", "vratio", "v20_60", "rngrel", "r10", "r20s", "hi20"]:
        for h in (1, 3, 5):
            x = r[r["i"] % h == 0].dropna(subset=[f, f"f{h}"]).copy()
            x["ex"] = x[f"f{h}"] - x["drift"] * h
            q = pd.qcut(x[f].rank(method="first"), 3, labels=False)
            m = x.groupby(q)["ex"].mean()
            lo = x.loc[q == 0, "ex"]; hi = x.loc[q == 2, "ex"]
            t = stats.ttest_ind(hi, lo, equal_var=False).statistic
            rho = stats.spearmanr(x[f], x["ex"])[0]
            res[f"{f}|h{h}"] = {"low3_bps": m.iloc[0]*1e4, "mid_bps": m.iloc[1]*1e4, "top3_bps": m.iloc[2]*1e4, "t_top-low": t, "rho": rho, "n": len(x)}
    out["feature terciles, excess fwd (regime)"] = pd.DataFrame(res).T.round(3)
    # per-coin: pos vs ret1 correlation inside regime
    out["corr pos,ret1 by coin"] = r.groupby("coin").apply(lambda d: d["pos"].corr(d["ret1"]))
    # mean ret1 by month-of-regime-period position: early vs late in the period
    r = r.sort_values(["coin", "w", "i"])
    r["newp"] = (r.groupby(["coin", "w"])["i"].diff() != 1)
    r["pid"] = r["newp"].cumsum()
    r["age"] = r.groupby("pid").cumcount()
    r["ageb"] = pd.cut(r["age"], [-1, 9, 29, 59, 1000], labels=["0-9", "10-29", "30-59", "60+"])
    out["by days into regime period"] = r.groupby("ageb", observed=True).agg(n=("gain", "size"), ret1_bps=("ret1", lambda x: x.mean()*1e4), gain_bps=("gain", lambda x: x.mean()*1e4), pos=("pos", "mean"))
    out["n periods"] = int(r["pid"].nunique())
    return out
