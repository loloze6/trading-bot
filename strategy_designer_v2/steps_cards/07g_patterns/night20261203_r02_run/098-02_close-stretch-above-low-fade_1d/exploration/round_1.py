def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True).copy()
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]
            rng = (h - l)
            b["coin"] = coin; b["win"] = w
            b["clv"] = (c - l) / rng.replace(0, np.nan)
            b["r1"] = c.pct_change()
            b["r3"] = c / c.shift(3) - 1
            b["r10"] = c / c.shift(10) - 1
            b["r20"] = c / c.shift(20) - 1
            mr = rng.shift(1).rolling(30, min_periods=20).mean()
            b["rng_rel"] = rng / mr
            b["r1_rel"] = b["r1"] / (mr / c.shift(1))
            b["r3_rel"] = b["r3"] / (mr / c.shift(3))
            b["r10_rel"] = b["r10"] / (mr / c.shift(10))
            b["pos20"] = (c - l.rolling(20).min()) / (h.rolling(20).max() - l.rolling(20).min())
            b["vol_rel"] = b["volume"] / b["volume"].shift(1).rolling(30, min_periods=20).mean()
            b["up_run"] = (b["r1"] > 0).astype(int).groupby((b["r1"] <= 0).cumsum()).cumsum()
            b["nxt"] = c.shift(-1) / c - 1
            b["nxt3"] = c.shift(-3) / c - 1
            b["pos"] = b["postRebalance_current_allocation"]
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            b["grid3"] = (np.arange(len(b)) % 3 == 0)
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(b)
    a = pd.concat(rows, ignore_index=True)
    drift = a.groupby("coin")["nxt"].mean()
    a["ex"] = a["nxt"] - a["coin"].map(drift)
    cc = a[(a.regime_trend == "choppy") & (a.regime_agitation == "calm")].dropna(subset=["nxt"])
    out = {}
    out["counts"] = cc.groupby("coin").agg(n=("nxt", "size"), mean_nxt=("nxt", "mean"), mean_ex=("ex", "mean"))
    out["by_window"] = cc.groupby("win").agg(n=("ex", "size"), ex=("ex", "mean"), pos=("pos", "mean"))
    feats = ["clv", "r1_rel", "r3_rel", "r10_rel", "r20", "rng_rel", "pos20", "vol_rel", "up_run"]
    res = []
    for f in feats:
        d = cc.dropna(subset=[f, "ex"])
        # day-clustered slope t via daily sums of rank-correlation contribution
        x = d[f].rank(pct=True) - 0.5
        y = d["ex"]
        contrib = (x * (y - y.mean())).groupby(d["day"]).sum()
        t = contrib.mean() / (contrib.std(ddof=1) / np.sqrt(len(contrib)))
        q = pd.qcut(d[f], 5, labels=False, duplicates="drop")
        qm = d.groupby(q)["ex"].mean()
        res.append({"feat": f, "n": len(d), "t_rankcov": t,
                    **{f"q{int(k)+1}_bps": v * 1e4 for k, v in qm.items()}})
    out["features_nextday"] = pd.DataFrame(res).set_index("feat")
    res3 = []
    g3 = cc[cc.grid3].copy()
    g3["ex3"] = g3["nxt3"] - g3["coin"].map(a.groupby("coin")["nxt3"].mean())
    for f in feats:
        d = g3.dropna(subset=[f, "ex3"])
        x = d[f].rank(pct=True) - 0.5; y = d["ex3"]
        contrib = (x * (y - y.mean())).groupby(d["day"]).sum()
        t = contrib.mean() / (contrib.std(ddof=1) / np.sqrt(len(contrib)))
        q = pd.qcut(d[f], 5, labels=False, duplicates="drop")
        res3.append({"feat": f, "n": len(d), "t": t, **{f"q{int(k)+1}_bps": v * 1e4 for k, v in d.groupby(q)["ex3"].mean().items()}})
    out["features_3day"] = pd.DataFrame(res3).set_index("feat")
    wd = cc.groupby("wd")["ex"].agg(["size", "mean", "std"])
    wd["t"] = wd["mean"] / (wd["std"] / np.sqrt(wd["size"]))
    out["weekday"] = wd
    out["by_year"] = cc.groupby("yr")["ex"].agg(["size", "mean"])
    return out
