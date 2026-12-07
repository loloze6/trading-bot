def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]; trades = data["trades"]; days = data["days"]
    out = {}
    H = [1, 3, 5, 10]
    rows = []
    drift = {}
    for coin, ws in bars.items():
        for h in H:
            allr = []
            for w, b in ws.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                allr += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(allr) if allr else np.nan
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"]; hi = b["high"]; lo = b["low"]; op = b["open"]
            rng = (hi - lo) / c
            up = (c.pct_change() > 0).astype(float)
            f = pd.DataFrame({
                "rm": rng / rng.rolling(20).mean() - 1,
                "r5": c.pct_change(5),
                "r10": c.pct_change(10),
                "dhi": c / hi.rolling(20).max() - 1,
                "dhi60": c / hi.rolling(60).max() - 1,
                "ups5": up.rolling(5).sum(),
                "lw": (np.minimum(op, c) - lo) / (hi - lo),
                "inreg": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated"),
            })
            for h in H:
                idx = np.arange(0, len(c) - h, h)
                fr = c.values[idx + h] / c.values[idx] - 1
                g = f.iloc[idx].copy()
                g["h"] = h; g["ex"] = fr - drift[(coin, h)]; g["coin"] = coin; g["w"] = w
                g["yr"] = pd.to_datetime(b["timestamp"]).iloc[idx].dt.year.values
                g["day"] = pd.to_datetime(b["timestamp"]).iloc[idx].dt.floor("D").values
                rows.append(g)
    D = pd.concat(rows)
    R = D[D.inreg]

    def dayt(x, feat):
        # slope of ex on standardized rank feature; day-clustered t of product
        x = x.dropna(subset=[feat, "ex"]).copy()
        z = (x[feat].rank() - x[feat].rank().mean()); z = z / z.std()
        x["p"] = z * (x["ex"] - x["ex"].mean())
        s = x.groupby("day")["p"].sum()
        return round(s.mean() / s.std() * np.sqrt(len(s)), 2), len(s)

    res = {}
    for feat in ["dhi", "dhi60", "r5", "r10", "ups5", "lw", "rm"]:
        for h in H:
            res[(feat, h)] = str(dayt(R[R.h == h], feat))
    out["day-clustered rank-t (t,days)"] = pd.Series(res).unstack()

    def qtab(feat, h, q=4):
        x = R[(R.h == h)].dropna(subset=[feat, "ex"])
        x = x.assign(q=pd.qcut(x[feat].rank(method="first"), q, labels=False))
        t = x.groupby("q")["ex"].agg(["mean", "count"])
        t["med_feat"] = x.groupby("q")[feat].median()
        return t.round(4)
    out["q dhi60 h5"] = qtab("dhi60", 5)
    out["q r10 h10"] = qtab("r10", 10)
    out["q lw h3"] = qtab("lw", 3)
    # consistency of dhi and r5 by year (top half minus bottom half)
    for feat, h in [("dhi", 5), ("r5", 5), ("dhi60", 5)]:
        x = R[R.h == h].dropna(subset=[feat])
        x = x.assign(top=x[feat] > x[feat].median())
        out[f"{feat} h{h} top-bottom by year"] = x.groupby(["yr", "top"])["ex"].mean().unstack().assign(n=x.groupby("yr").size()).round(4)
    # wide days by direction on h3: rm tercile x up
    x = R[R.h == 3].dropna(subset=["rm"])
    out["h3 rm in out-of-regime: spearman"] = str(stats.spearmanr(D[(D.h == 3) & ~D.inreg].dropna(subset=["rm"])["rm"], D[(D.h == 3) & ~D.inreg].dropna(subset=["rm"])["ex"]))
    # trades
    T = []
    for coin, ws in trades.items():
        for w, t in ws.items():
            if len(t):
                T.append(t.assign(coin=coin))
    T = pd.concat(T)
    T["dur_d"] = T["duration_minutes"] / 1440
    T["fq"] = pd.qcut(T["entry_forecast"].rank(method="first"), 4, labels=False)
    out["trades by entry forecast quartile"] = T.groupby("fq")[["net_profit_loss_percent", "dur_d", "entry_forecast"]].agg(["mean"]).round(3).assign(n=T.groupby("fq").size())
    out["trades dur buckets"] = T.groupby(pd.cut(T.dur_d, [0, 3, 5, 10, 30, 1000]))["net_profit_loss_percent"].agg(["mean", "count"]).round(3)
    return out
