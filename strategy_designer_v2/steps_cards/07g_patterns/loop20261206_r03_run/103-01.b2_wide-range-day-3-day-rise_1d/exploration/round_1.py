def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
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
            c = b["close"]; hi = b["high"]; lo = b["low"]
            rng = (hi - lo) / c
            f = pd.DataFrame({
                "rm": rng / rng.rolling(20).mean() - 1,
                "clv": (c - lo) / (hi - lo),
                "r1": c.pct_change(),
                "r5": c.pct_change(5),
                "r20": c.pct_change(20),
                "dhi": c / hi.rolling(20).max() - 1,
                "vr": b["volume"] / b["volume"].rolling(20).mean(),
                "rv": c.pct_change().rolling(20).std(),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "inreg": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated"),
            })
            for h in H:
                idx = np.arange(0, len(c) - h, h)
                fr = c.values[idx + h] / c.values[idx] - 1
                g = f.iloc[idx].copy()
                g["h"] = h; g["ex"] = fr - drift[(coin, h)]; g["coin"] = coin; g["w"] = w
                g["day"] = pd.to_datetime(b["timestamp"]).iloc[idx].dt.floor("D").values
                rows.append(g)
    D = pd.concat(rows)
    R = D[D.inreg]
    out["cases by h in regime"] = R.groupby("h").size()

    def qtab(feat, h, q=5):
        x = R[(R.h == h)].dropna(subset=[feat, "ex"])
        x = x.assign(q=pd.qcut(x[feat].rank(method="first"), q, labels=False))
        t = x.groupby("q")["ex"].agg(["mean", "count", lambda s: s.mean() / s.std() * np.sqrt(len(s))])
        t.columns = ["mean_ex", "n", "t"]
        t["feat_med"] = x.groupby("q")[feat].median()
        return t.round(4)

    corr = {}
    for feat in ["rm", "clv", "r1", "r5", "r20", "dhi", "vr", "rv"]:
        for h in H:
            x = R[R.h == h].dropna(subset=[feat, "ex"])
            r, p = stats.spearmanr(x[feat], x["ex"])
            corr[(feat, h)] = (round(r, 3), len(x), round(r * np.sqrt(len(x) - 2) / np.sqrt(1 - r * r), 2))
    out["spearman (rho,n,t) feat x h"] = pd.Series(corr).apply(str).unstack()
    for feat in ["rm", "r5", "r20", "dhi", "rv"]:
        out[f"quint {feat} h5"] = qtab(feat, 5)
    out["quint rm h10"] = qtab("rm", 10)
    # wide days split by clv / direction
    x = R[(R.h == 3)].dropna(subset=["rm", "clv", "r1"])
    x = x.assign(wide=x.rm > x.rm.quantile(0.66), up=x.r1 > 0, hiclose=x.clv > 0.5)
    out["h3 wide x up"] = x.groupby(["wide", "up"])["ex"].agg(["mean", "count"]).round(4)
    out["h3 wide x hiclose"] = x.groupby(["wide", "hiclose"])["ex"].agg(["mean", "count"]).round(4)
    x5 = R[R.h == 5]
    out["weekday h5 ex"] = x5.groupby("wd")["ex"].agg(["mean", "count"]).round(4)
    out["by coin h5 ex in regime vs out"] = D[D.h == 5].groupby(["coin", "inreg"])["ex"].agg(["mean", "count"]).round(4)
    return out
