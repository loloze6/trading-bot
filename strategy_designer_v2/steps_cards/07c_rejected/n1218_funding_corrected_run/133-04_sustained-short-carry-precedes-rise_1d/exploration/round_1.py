def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            f = b["forecast"].values
            fr = b["funding_rate"].values if "funding_rate" in b else np.full(len(b), np.nan)
            f7 = b.get("debug_info.components.funding_7d.post_pipeline_value", pd.Series(np.nan, index=b.index)).values
            f90 = b.get("debug_info.components.funding_90d.post_pipeline_value", pd.Series(np.nan, index=b.index)).values
            fr7 = pd.Series(fr).rolling(7, min_periods=5).mean().values
            n = len(b)
            for h in (1, 3, 5, 10, 20):
                for t in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, t=t, day=str(b["timestamp"].iloc[t])[:10],
                                     yr=str(b["timestamp"].iloc[t])[:4],
                                     ret=c[t + h] / c[t] - 1, fc=f[t], fr=fr[t], fr7=fr7[t],
                                     f7=f7[t], f90=f90[t],
                                     tr=b["regime_trend"].iloc[t], ag=b["regime_agitation"].iloc[t]))
    df = pd.DataFrame(rows)
    df["dret"] = df["ret"] - df.groupby(["coin", "h"])["ret"].transform("mean")

    def slope_t(d, x):
        d = d.dropna(subset=[x, "dret"])
        if len(d) < 30: return pd.Series(dict(n=len(d), slope=np.nan, t=np.nan))
        X = d[x] - d[x].mean(); y = d["dret"]
        bta = (X * y).sum() / (X ** 2).sum()
        e = y - y.mean() - bta * X
        g = (X * e).groupby(d["day"]).sum()
        se = np.sqrt((g ** 2).sum()) / (X ** 2).sum()
        return pd.Series(dict(n=len(d), slope=bta, t=bta / se))

    out = {}
    out["by horizon, forecast"] = df.groupby("h").apply(lambda d: slope_t(d, "fc"))
    out["by horizon, 7d raw funding"] = df.groupby("h").apply(lambda d: slope_t(d, "fr7"))
    out["by horizon, fast z (f7)"] = df.groupby("h").apply(lambda d: slope_t(d, "f7"))
    d5 = df[df.h == 5].copy()
    d5["fq"] = pd.qcut(d5["fc"], 5, labels=False, duplicates="drop")
    out["h5 forecast quintile"] = d5.groupby("fq").agg(n=("dret", "size"), mean_fc=("fc", "mean"), mean_dret=("dret", "mean"), share_up=("ret", lambda s: (s > 0).mean()))
    d5["rq"] = pd.qcut(d5["fr7"], 5, labels=False, duplicates="drop")
    out["h5 raw 7d funding quintile"] = d5.groupby("rq").agg(n=("dret", "size"), mean_fr7=("fr7", "mean"), mean_dret=("dret", "mean"))
    out["h5 by coin"] = d5.groupby("coin").apply(lambda d: slope_t(d, "fc"))
    out["h5 by window"] = d5.groupby("w").apply(lambda d: slope_t(d, "fc"))
    out["h5 by trend"] = d5.groupby("tr").apply(lambda d: slope_t(d, "fc"))
    out["h5 by agitation"] = d5.groupby("ag").apply(lambda d: slope_t(d, "fc"))
    out["h5 long side fc>0"] = slope_t(d5[d5.fc > 0], "fc")
    out["h5 short side fc<0"] = slope_t(d5[d5.fc < 0], "fc")
    return out
