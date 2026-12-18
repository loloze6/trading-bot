import numpy as np, pandas as pd

def _cases(data, h):
    rows = []
    for coin, wins in data["bars"].items():
        allr, per = [], []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            pp = b.get("debug_info.components.funding7.post_pipeline_value")
            raw = b.get("debug_info.components.funding7.last_history_value")
            for i in range(0, len(b) - h, h):
                r = c[i + h] / c[i] - 1
                allr.append(r)
                past7 = c[i] / c[i - 7] - 1 if i >= 7 else np.nan
                per.append(dict(coin=coin, win=w, day=str(b["timestamp"].iloc[i])[:10],
                                year=str(b["timestamp"].iloc[i])[:4], r=r,
                                sig=(-pp.iloc[i] / 10.0) if pp is not None else np.nan,
                                raw=(-raw.iloc[i]) if raw is not None else np.nan,
                                past7=past7,
                                trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i]))
        m = np.mean(allr) if allr else np.nan
        for p in per:
            p["ex"] = p["r"] - m
            rows.append(p)
    return pd.DataFrame(rows)

def _slope(df, x="sig"):
    d = df.dropna(subset=[x, "ex"])
    if len(d) < 20:
        return pd.Series(dict(n=len(d), days=np.nan, slope=np.nan, t=np.nan))
    X = d[x] - d[x].mean(); y = d["ex"] - d["ex"].mean()
    b = (X * y).sum() / (X ** 2).sum()
    g = (X * (y - b * X)).groupby(d["day"]).sum(); G = len(g)
    se = np.sqrt((g ** 2).sum() * G / max(G - 1, 1)) / (X ** 2).sum()
    return pd.Series(dict(n=len(d), days=G, slope=b, t=b / se))

def _mt(s, days):
    g = s.groupby(days).sum(); n = len(s)
    se = np.sqrt(((g - g.mean() * 0) ** 2).sum()) / n
    dev = (s - s.mean()).groupby(days).sum()
    se = np.sqrt((dev ** 2).sum()) / n
    return s.mean() / se if se > 0 else np.nan

def _grp(d, key):
    return d.groupby(key).apply(lambda g: pd.Series(dict(n=len(g), days=g["day"].nunique(),
        ex_mean=g["ex"].mean(), t_dayclust=_mt(g["ex"], g["day"]))))

def explore(data):
    out = {}
    for h in [3, 5]:
        d = _cases(data, h).dropna(subset=["sig"]).copy()
        d["q"] = pd.qcut(d["sig"], 5, labels=False, duplicates="drop")
        out[f"h{h} quintile of ratio, day-clustered t"] = _grp(d, "q")
        out[f"h{h} ratio quintile x window (ex_mean)"] = d.pivot_table(index="q", columns="win", values="ex", aggfunc="mean")
    d = _cases(data, 5).dropna(subset=["sig"]).copy()
    d["fs"] = np.where(d["raw"] > 0, "pos", "neg")
    out["h5 funding<=0 by window"] = _grp(d[d.fs == "neg"], "win")
    out["h5 funding<=0 by coin"] = _grp(d[d.fs == "neg"], "coin")
    pos = d[d.fs == "pos"]
    out["h5 slope on ratio, positive funding only"] = _slope(pos)
    out["h5 slope on ratio, positive funding, by window"] = pos.groupby("win").apply(_slope)
    out["h5 slope on ratio, by year"] = d.groupby("year").apply(_slope)
    out["h5 slope on past 7d return (momentum check)"] = _slope(d, "past7")
    d["pr"] = d["past7"] - d.groupby("coin")["past7"].transform("mean")
    X = d.dropna(subset=["past7"]).copy()
    X["res"] = X["sig"] - np.polyfit(X["past7"], X["sig"], 1)[0] * X["past7"]
    out["h5 slope on ratio net of past 7d return"] = _slope(X, "res")
    out["corr ratio vs past7"] = float(X[["sig", "past7"]].corr().iloc[0, 1])
    return out
