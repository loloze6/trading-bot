import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H = 10
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            hi = c.rolling(30, min_periods=30).max()
            lo = c.rolling(30, min_periods=30).min()
            sd = r1.rolling(30, min_periods=20).std()
            depth = (c / hi - 1) / sd
            lift = (c / lo - 1) / sd
            r5p = (c / c.shift(5) - 1) / sd
            fwd = c.shift(-H) / c - 1
            n = len(b)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                rows.append(dict(coin=coin, w=w, trend=b["regime_trend"].iloc[i],
                                 agit=b["regime_agitation"].iloc[i], depth=depth.iloc[i],
                                 lift=lift.iloc[i], r5=r5p.iloc[i], r1=r1.iloc[i] / sd.iloc[i] if sd.iloc[i] else np.nan,
                                 fwd=fwd.iloc[i], fc=b["forecast"].iloc[i],
                                 pos=b["postRebalance_current_allocation"].iloc[i],
                                 wd=pd.Timestamp(b["timestamp"].iloc[i]).weekday()))
    g = pd.DataFrame(rows)
    g["ex"] = g["fwd"] - g.groupby("coin")["fwd"].transform("mean")
    out = {}
    out["cases by regime"] = g.groupby(["trend", "agit"])["ex"].agg(["count", "mean"])

    def slope(df, x):
        d = df[[x, "ex"]].dropna()
        if len(d) < 30: return pd.Series({"n": len(d), "slope": np.nan, "t": np.nan})
        s = stats.linregress(d[x], d["ex"])
        return pd.Series({"n": len(d), "slope": s.slope, "t": s.slope / s.stderr})
    res = {}
    for (t, a), df in g.groupby(["trend", "agit"]):
        for x in ["depth", "lift", "r5", "r1"]:
            s = slope(df, x); res[(t, a, x)] = s
    out["slope ex on measure by regime"] = pd.DataFrame(res).T

    # depth quintiles in choppy and falling
    q = g.dropna(subset=["depth"]).copy()
    q["dq"] = pd.qcut(q["depth"], 5, labels=False, duplicates="drop")
    out["depth quintile x trend mean ex"] = q.pivot_table(index="dq", columns="trend", values="ex", aggfunc="mean")
    out["depth quintile x trend n"] = q.pivot_table(index="dq", columns="trend", values="ex", aggfunc="count")
    q["lq"] = pd.qcut(q["lift"], 5, labels=False, duplicates="drop")
    out["lift quintile x trend mean ex"] = q.pivot_table(index="lq", columns="trend", values="ex", aggfunc="mean")
    ch = q[q.trend == "choppy"]
    out["choppy depth q x agit"] = ch.pivot_table(index="dq", columns="agit", values="ex", aggfunc=["mean", "count"])

    # book daily
    dl = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; d["w"] = w; dl.append(d)
    D = pd.concat(dl)
    D["year"] = pd.to_datetime(D["day"]).dt.year
    D["wd"] = pd.to_datetime(D["day"]).dt.weekday
    act = D[D["book_return"].abs() > 0]
    out["book coin-day by year"] = act.groupby("year")["book_return"].agg(["count", "mean"])
    out["book coin-day by coin"] = act.groupby("coin")["book_return"].agg(["count", "mean", "sum"])
    return out
