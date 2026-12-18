import numpy as np, pandas as pd
from scipy import stats

def _cases(data, h):
    rows = []
    for coin, wins in data["bars"].items():
        # coin mean h-return over all windows (grid)
        allr = []
        per = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            pp = b.get("debug_info.components.funding7.post_pipeline_value")
            raw = b.get("debug_info.components.funding7.last_history_value")
            for i in range(0, len(b) - h, h):
                r = c[i + h] / c[i] - 1
                allr.append(r)
                per.append(dict(coin=coin, win=w, day=str(b["timestamp"].iloc[i])[:10],
                                r=r, sig=(-pp.iloc[i] / 10.0) if pp is not None else np.nan,
                                raw=(-raw.iloc[i]) if raw is not None else np.nan,
                                fc=b["forecast"].iloc[i],
                                trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i],
                                year=str(b["timestamp"].iloc[i])[:4]))
        m = np.mean(allr) if allr else np.nan
        for p in per:
            p["ex"] = p["r"] - m
            rows.append(p)
    return pd.DataFrame(rows)

def _slope(df, x="sig"):
    d = df.dropna(subset=[x, "ex"])
    if len(d) < 20:
        return pd.Series(dict(n=len(d), slope=np.nan, t=np.nan))
    X = d[x] - d[x].mean()
    y = d["ex"] - d["ex"].mean()
    b = (X * y).sum() / (X ** 2).sum()
    res = y - b * X
    g = (X * res).groupby(d["day"]).sum()
    G = len(g)
    se = np.sqrt((g ** 2).sum() * G / max(G - 1, 1)) / (X ** 2).sum()
    return pd.Series(dict(n=len(d), days=G, slope=b, t=b / se))

def explore(data):
    out = {}
    hz = {}
    for h in [1, 2, 3, 5, 10, 20]:
        df = _cases(data, h)
        hz[h] = _slope(df)
    out["slope of excess return on funding ratio (ratio=7d funding / usual; idea predicts negative), by horizon"] = pd.DataFrame(hz).T
    df = _cases(data, 5)
    d = df.dropna(subset=["sig"]).copy()
    d["q"] = pd.qcut(d["sig"], 5, labels=False, duplicates="drop")
    out["h5 by quintile of funding ratio"] = d.groupby("q").agg(sig_mean=("sig", "mean"), raw_bp=("raw", "mean"),
        n=("ex", "size"), ex_mean=("ex", "mean"), r_mean=("r", "mean"),
        t=("ex", lambda s: s.mean() / (s.std() / np.sqrt(len(s)))))
    out["h5 slope by trend"] = d.groupby("trend").apply(_slope)
    out["h5 slope by agitation"] = d.groupby("agit").apply(_slope)
    out["h5 slope by coin"] = d.groupby("coin").apply(_slope)
    out["h5 slope by window"] = d.groupby("win").apply(_slope)
    d["fsign"] = np.where(d["raw"] > 0, "funding positive", "funding <=0")
    out["h5 by raw funding sign"] = d.groupby("fsign").agg(n=("ex", "size"), ex_mean=("ex", "mean"),
        t=("ex", lambda s: s.mean() / (s.std() / np.sqrt(len(s)))))
    out["h5 slope on raw 7d funding (bp)"] = _slope(d, "raw")
    d10 = _cases(data, 10).dropna(subset=["sig"])
    out["h10 slope by trend"] = d10.groupby("trend").apply(_slope)
    d10["q"] = pd.qcut(d10["sig"], 5, labels=False, duplicates="drop")
    out["h10 by quintile"] = d10.groupby("q").agg(n=("ex", "size"), ex_mean=("ex", "mean"),
        t=("ex", lambda s: s.mean() / (s.std() / np.sqrt(len(s)))))
    out["signal describe"] = d["sig"].describe()
    return out
