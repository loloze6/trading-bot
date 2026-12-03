def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            hi = b["high"].rolling(20, min_periods=20).max()
            lo = b["low"].rolling(20, min_periods=20).min()
            pos = (b["close"] - lo) / (hi - lo) * 2 - 1  # -1 bottom, +1 top
            c = b["close"].values
            n = len(b)
            for h in (1, 3, 5, 10):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, i=i, pos=pos.iloc[i],
                                     ret=c[i + h] / c[i] - 1,
                                     tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                                     yr=pd.Timestamp(b["timestamp"].iloc[i]).year,
                                     ts=str(b["timestamp"].iloc[i])[:10]))
    d = pd.DataFrame(rows).dropna(subset=["pos"])
    d["drift"] = d.groupby(["coin", "h"])["ret"].transform("mean")
    d["ex"] = d["ret"] - d["drift"]
    d["bucket"] = pd.cut(d["pos"], [-1.01, -0.6, -0.2, 0.2, 0.6, 1.01],
                         labels=["bot", "lowmid", "mid", "highmid", "top"])
    out = {}
    cc = d[(d.tr == "choppy") & (d.ag == "calm")]
    ca = d[(d.tr == "choppy") & (d.ag == "agitated")]
    def tab(x):
        g = x.groupby(["h", "bucket"], observed=True)["ex"]
        t = g.agg(["count", "mean", "std"])
        t["t"] = t["mean"] / (t["std"] / np.sqrt(t["count"]))
        t["mean_total"] = x.groupby(["h", "bucket"], observed=True)["ret"].mean()
        return t.round(4)
    out["choppy calm by bucket"] = tab(cc)
    out["choppy agitated by bucket"] = tab(ca)
    def slope(x):
        r = []
        for h, g in x.groupby("h"):
            s = stats.linregress(g["pos"], g["ex"])
            r.append(dict(h=h, n=len(g), slope=s.slope, t=s.slope / s.stderr))
        return pd.DataFrame(r).round(4)
    out["slope ex on pos, choppy calm"] = slope(cc)
    out["slope ex on pos, choppy agitated"] = slope(ca)
    out["slope ex on pos, all regimes"] = slope(d)
    c5 = cc[cc.h == 5]
    out["cc h5 by coin, top vs bottom"] = c5.groupby(["coin", "bucket"], observed=True)["ex"].agg(["count", "mean"]).round(4).unstack()
    out["cc h5 by year"] = c5.groupby(["yr", "bucket"], observed=True)["ex"].mean().round(4).unstack()
    out["cc h5 year counts"] = c5.groupby("yr").size()
    out["drift per coin h5"] = d[d.h == 5].groupby("coin")["ret"].agg(["mean", "std", "count"]).round(4)
    return out
