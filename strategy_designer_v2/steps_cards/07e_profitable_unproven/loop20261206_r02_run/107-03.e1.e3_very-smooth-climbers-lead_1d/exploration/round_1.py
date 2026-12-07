import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    out = {}
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        # coin mean daily return over all windows
        allr = []
        for w, b in wins.items():
            allr.append(b["close"].pct_change().dropna())
        mu = pd.concat(allr).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]
            d = pd.DataFrame({"coin": coin, "w": w, "year": pd.to_datetime(b["timestamp"]).dt.year,
                              "pos": b["postRebalance_current_allocation"].fillna(0),
                              "fc": b["forecast"].fillna(0),
                              "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                              "r1": c.shift(-1) / c - 1, "mu": mu, "i": np.arange(len(b))})
            for h in [1, 3, 5, 10, 20]:
                d[f"f{h}"] = c.shift(-h) / c - 1
            lr = np.log(c).diff()
            d["ret20"] = c / c.shift(20) - 1
            d["smooth"] = np.log(c / c.shift(20)) / (lr.rolling(20).std() * np.sqrt(20))
            d["up20"] = (lr > 0).rolling(20).mean()
            d["ret60"] = c / c.shift(60) - 1
            d["ts"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    R = D[D.rc & D.r1.notna()].copy()
    R["gain"] = R.pos * R.r1
    R["mkt"] = R.pos * R.mu
    day = R.groupby("ts").agg(gain=("gain", "mean"), mkt=("mkt", "mean"), hold=("r1", "mean"))
    out["book days"] = pd.Series({"n_days": len(day), "mean_gain_bps": day.gain.mean()*1e4,
                                  "market_part_bps": day.mkt.mean()*1e4,
                                  "timing_bps": (day.gain - day.mkt).mean()*1e4,
                                  "t_gain": stats.ttest_1samp(day.gain, 0).statistic,
                                  "t_timing": stats.ttest_1samp(day.gain-day.mkt, 0).statistic,
                                  "hold_bps": day.hold.mean()*1e4})
    out["by coin"] = R.groupby("coin").agg(n=("gain", "size"), sum_gain=("gain", "sum"),
                                           mkt=("mkt", "sum"), inpos=("pos", lambda x: (x > 0).mean()),
                                           hold_mean_bps=("r1", lambda x: x.mean()*1e4))
    out["by year"] = R.groupby("year").agg(n=("gain", "size"), sum_gain=("gain", "sum"), mkt=("mkt", "sum"),
                                           hold_mean_bps=("r1", lambda x: x.mean()*1e4))
    out["by window"] = R.groupby("w").agg(n=("gain", "size"), sum_gain=("gain", "sum"), mkt=("mkt", "sum"))
    # top days concentration
    g = day.gain.sort_values(ascending=False)
    out["concentration"] = pd.Series({"total": g.sum(), "top10_days": g.head(10).sum(), "top20": g.head(20).sum(),
                                      "bottom10": g.tail(10).sum()})
    # in position vs flat inside regime, next-day returns
    R["inpos"] = R.pos > 0
    out["rc next-day ret by in position (bps)"] = R.groupby("inpos").r1.agg(["size", "mean"]).assign(mean=lambda x: x["mean"]*1e4)
    # forward returns by horizon, grid per horizon, in regime, fc>0 vs fc==0
    res = []
    for h in [1, 3, 5, 10, 20]:
        G = D[(D.i % h == 0) & D.rc & D[f"f{h}"].notna()].copy()
        G["fcp"] = G.fc > 0
        for k, s in G.groupby("fcp"):
            res.append({"h": h, "fc>0": k, "n": len(s), "mean%": s[f"f{h}"].mean()*100})
        P = G[G.fcp]
        res.append({"h": h, "fc>0": "corr fc", "n": len(P),
                    "mean%": stats.spearmanr(P.fc, P[f"f{h}"]).correlation})
    out["fwd by horizon"] = pd.DataFrame(res)
    # quintiles of predictors on 5-day grid in regime
    G = D[(D.i % 5 == 0) & D.rc & D.f5.notna() & D.smooth.notna()].copy()
    q = []
    for v in ["ret20", "smooth", "up20", "ret60"]:
        G["q"] = pd.qcut(G[v].rank(method="first"), 5, labels=False)
        t = G.groupby("q").f5.mean()*100
        t.name = v
        q.append(t)
    out["rc 5d fwd% by quintile"] = pd.concat(q, axis=1)
    G10 = D[(D.i % 10 == 0) & D.rc & D.f10.notna() & D.smooth.notna()].copy()
    q = []
    for v in ["ret20", "smooth", "up20", "ret60"]:
        G10["q"] = pd.qcut(G10[v].rank(method="first"), 5, labels=False)
        t = G10.groupby("q").f10.mean()*100
        t.name = v
        q.append(t)
    out["rc 10d fwd% by quintile"] = pd.concat(q, axis=1)
    return out
