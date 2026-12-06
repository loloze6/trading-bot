import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    FC = "debug_info.components.scaled_rise_5d.post_pipeline_value"
    rows = []
    for coin, wins in bars.items():
        # drift per horizon on grid over all windows
        for h in [1, 3, 5, 10, 20]:
            allr = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                allr += list(c[idx + h] / c[idx] - 1)
            drift = np.mean(allr) if allr else np.nan
            usual = np.std(allr, ddof=1) if len(allr) > 1 else np.nan
            for w, b in wins.items():
                b = b.reset_index(drop=True)
                c = b["close"].values
                lr = np.log(b["close"]).diff()
                sd20 = lr.rolling(20).std()
                raw = (b["close"] / b["close"].shift(5) - 1) / (sd20 * np.sqrt(5))
                idx = np.arange(0, len(c) - h, h)
                for i in idx:
                    rows.append(dict(coin=coin, w=w, h=h, day=i, ts=b["timestamp"].iloc[i],
                                     year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                                     fc=b[FC].iloc[i] if FC in b else np.nan,
                                     raw=raw.iloc[i], tr=b["regime_trend"].iloc[i],
                                     ag=b["regime_agitation"].iloc[i],
                                     ex=c[i + h] / c[i] - 1 - drift, usual=usual))
    df = pd.DataFrame(rows)
    df["dkey"] = pd.to_datetime(df["ts"]).dt.floor("D")
    rc = df[(df.tr == "rising") & (df.ag == "calm")]

    def slope(d, x):
        d = d.dropna(subset=[x, "ex"])
        if len(d) < 10:
            return pd.Series(dict(n=len(d), slope=np.nan, t=np.nan, mean_ex=np.nan))
        X = d[x].values; y = d["ex"].values
        Xc = X - X.mean(); b = (Xc * (y - y.mean())).sum() / (Xc ** 2).sum()
        res = y - y.mean() - b * Xc
        g = pd.Series(Xc * res).groupby(d["dkey"].values).sum()
        se = np.sqrt((g ** 2).sum()) / (Xc ** 2).sum()
        return pd.Series(dict(n=len(d), slope=b, t=b / se, mean_ex=y.mean()))

    out = {}
    pos = rc[rc.fc > 0]
    out["by horizon, fc>0 rising calm"] = pos.groupby("h").apply(lambda d: slope(d, "fc"))
    out["by horizon, raw all rising calm"] = rc.groupby("h").apply(lambda d: slope(d, "raw"))
    p5 = pos[pos.h == 5]
    out["h5 fc>0 by coin"] = p5.groupby("coin").apply(lambda d: slope(d, "fc"))
    out["h5 fc>0 by year"] = p5.groupby("year").apply(lambda d: slope(d, "fc"))
    r5 = rc[rc.h == 5].copy()
    r5["q"] = pd.qcut(r5["raw"], 5, labels=False, duplicates="drop")
    out["h5 rising calm raw quintile"] = r5.groupby("q").agg(n=("ex", "size"), raw=("raw", "mean"),
        mean_ex=("ex", "mean"), t=("ex", lambda s: s.mean() / (s.std() / np.sqrt(len(s)))))
    a5 = df[(df.h == 5)]
    a5 = a5.assign(reg=a5.tr + "_" + a5.ag)
    out["h5 raw slope by regime"] = a5.groupby("reg").apply(lambda d: slope(d, "raw"))
    for h in [10, 20]:
        x = rc[rc.h == h].copy()
        x["q"] = pd.qcut(x["raw"], 3, labels=False, duplicates="drop")
        out[f"h{h} rising calm raw tercile"] = x.groupby("q").agg(n=("ex", "size"), mean_ex=("ex", "mean"))
    return out
