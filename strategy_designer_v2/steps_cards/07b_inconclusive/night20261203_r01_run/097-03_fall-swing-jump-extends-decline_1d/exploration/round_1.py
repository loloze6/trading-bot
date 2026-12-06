def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            ret3 = c / c.shift(3) - 1
            sd20 = r1.rolling(20).std()
            sd5 = r1.rolling(5).std()
            depth = ret3 / (sd20 * np.sqrt(3))
            ratio = sd5 / sd20 - 1
            ret20 = c / c.shift(20) - 1
            inreg = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            day = pd.to_datetime(b["timestamp"]).dt.floor("D")
            for h in (3, 5, 10):
                fwd = c.shift(-h) / c - 1
                grid = np.arange(0, len(b), h)
                for i in grid:
                    rows.append(dict(coin=coin, w=w, h=h, fwd=fwd.iloc[i], inreg=bool(inreg.iloc[i]),
                                     ret3=ret3.iloc[i], depth=depth.iloc[i], ratio=ratio.iloc[i],
                                     ret20=ret20.iloc[i], fc=b["forecast"].iloc[i], day=day.iloc[i],
                                     year=day.iloc[i].year))
    df = pd.DataFrame(rows).dropna(subset=["fwd"])
    drift = df.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    df = df.join(drift, on=["coin", "h"])
    df["ex"] = -(df["fwd"] - df["drift"])   # short-direction excess
    def tday(s):
        g = s.groupby(level=0).sum() if False else s
        return g
    def summ(sub):
        if len(sub) < 3:
            return pd.Series(dict(n=len(sub), mean=np.nan, t=np.nan, days=0))
        dsum = (sub["ex"] - sub["ex"].mean()).groupby(sub["day"]).sum()
        D = len(dsum)
        se = np.sqrt((dsum ** 2).sum() * D / max(D - 1, 1)) / len(sub)
        return pd.Series(dict(n=len(sub), mean=sub["ex"].mean(), t=sub["ex"].mean() / se if se > 0 else np.nan, days=D))
    sit = df[df.inreg & (df.ret3 < 0)].copy()
    out["by horizon, fall in regime"] = sit.groupby("h").apply(summ)
    out["by horizon, all regime bars"] = df[df.inreg].groupby("h").apply(summ)
    out["by horizon, regime, 3d rise"] = df[df.inreg & (df.ret3 >= 0)].groupby("h").apply(summ)
    for h in (5, 10):
        s = sit[sit.h == h].copy()
        s["dq"] = pd.qcut(s["depth"], 3, labels=["deep", "mid", "shallow"])
        s["rq"] = pd.qcut(s["ratio"], 3, labels=["low", "mid", "high"])
        out[f"h{h} by fall depth tercile"] = s.groupby("dq").apply(summ)
        out[f"h{h} by swing ratio tercile"] = s.groupby("rq").apply(summ)
        out[f"h{h} by coin"] = s.groupby("coin").apply(summ)
        out[f"h{h} by year"] = s.groupby("year").apply(summ)
        s["r20"] = np.where(s["ret20"] > 0, "20d up", "20d down")
        out[f"h{h} by 20d return sign"] = s.groupby("r20").apply(summ)
        out[f"h{h} spearman depth vs ex"] = float(stats.spearmanr(-s["depth"], s["ex"], nan_policy="omit")[0])
        out[f"h{h} spearman ratio vs ex"] = float(stats.spearmanr(s["ratio"], s["ex"], nan_policy="omit")[0])
    return out
