def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            hi30 = c.rolling(30, min_periods=30).max()
            depth = c / hi30 - 1
            ret1 = c.pct_change()
            vol30 = ret1.rolling(30, min_periods=20).std()
            r5p = c / c.shift(5) - 1
            ts = pd.to_datetime(b["timestamp"])
            for h in (5, 10):
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                for i in idx:
                    if np.isnan(fwd.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, day=ts.iloc[i].normalize(),
                                     trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i],
                                     depth=depth.iloc[i], z1=ret1.iloc[i] / vol30.iloc[i] if vol30.iloc[i] > 0 else np.nan,
                                     z5=r5p.iloc[i] / (vol30.iloc[i] * np.sqrt(5)) if vol30.iloc[i] > 0 else np.nan,
                                     wd=ts.iloc[i].weekday(), fwd=fwd.iloc[i], fc=b["forecast"].iloc[i]))
    df = pd.DataFrame(rows)
    df["drift"] = df.groupby(["coin", "h"])["fwd"].transform("mean")
    df["ex"] = df["fwd"] - df["drift"]

    def summ(g):
        ds = g.groupby("day")["ex"].sum()
        n = len(ds)
        t = ds.mean() / (ds.std(ddof=1) / np.sqrt(n)) if n > 2 else np.nan
        return pd.Series(dict(n=len(g), days=n, ex_mean=g["ex"].mean(), fwd_mean=g["fwd"].mean(), t_day=t))

    out = {}
    d10 = df[df.h == 10].dropna(subset=["depth"]).copy()
    d10["dq"] = d10.groupby("coin")["depth"].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False))
    out["h10 depth quintile x trend"] = d10[d10.trend != "unknown"].groupby(["trend", "dq"]).apply(summ)
    out["h10 choppy depth q x agitation"] = d10[d10.trend == "choppy"].groupby(["agit", "dq"]).apply(summ)
    d5 = df[df.h == 5].dropna(subset=["z1"]).copy()
    d5["zq"] = pd.cut(d5["z1"], [-np.inf, -2, -1, 1, 2, np.inf])
    out["h5 after 1-day move (z) all"] = d5.groupby("zq").apply(summ)
    out["h5 after 1-day move by trend"] = d5[d5.trend != "unknown"].groupby(["trend", "zq"]).apply(summ)
    d5b = df[df.h == 5].dropna(subset=["z5"]).copy()
    d5b["z5q"] = pd.cut(d5b["z5"], [-np.inf, -1.5, -0.5, 0.5, 1.5, np.inf])
    out["h5 after 5-day move (z) by trend x agit"] = d5b[(d5b.trend != "unknown") & (d5b.agit != "unknown")].groupby(["trend", "agit", "z5q"]).apply(summ)

    # daily coin returns by weekday and regime
    dl = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            nxt = c.shift(-1) / c - 1
            pos = b["postRebalance_current_allocation"].astype(float)
            dl.append(pd.DataFrame(dict(wd=pd.to_datetime(b["timestamp"]).dt.weekday, trend=b["regime_trend"],
                                        agit=b["regime_agitation"], nxt=nxt, pos=pos, gain=pos * nxt)))
    dl = pd.concat(dl).dropna(subset=["nxt"])
    g = dl.groupby("wd")["nxt"]
    out["next-day return by weekday"] = pd.DataFrame(dict(n=g.size(), mean=g.mean(), t=g.mean() / (g.std() / np.sqrt(g.size()))))
    ch = dl[dl.trend == "choppy"]
    g = ch.groupby("agit")["gain"]
    out["book gain per coin-bar in choppy by agitation"] = pd.DataFrame(dict(n=g.size(), mean=g.mean(), t=g.mean() / (g.std() / np.sqrt(g.size()))))
    g = ch[ch.pos != 0].groupby("agit")["nxt"]
    out["coin next-day ret when short, choppy by agit"] = pd.DataFrame(dict(n=g.size(), mean=g.mean()))
    return out
