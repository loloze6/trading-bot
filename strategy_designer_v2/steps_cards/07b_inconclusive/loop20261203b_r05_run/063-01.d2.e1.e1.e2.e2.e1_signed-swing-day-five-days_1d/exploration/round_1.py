def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    H = [1, 3, 5, 10]
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            f = b["forecast"].values
            raw = b.get("debug_info.components.scaled_day_move.last_history_value")
            ts = pd.to_datetime(b["timestamp"])
            for h in H:
                for i in range(0, len(c) - h, h):
                    if f[i] == 0 or not (b.loc[i, "regime_trend"] == "rising" and b.loc[i, "regime_agitation"] == "calm"):
                        continue
                    r = c[i + h] / c[i] - 1
                    rows.append(dict(coin=coin, win=w, h=h, f=f[i],
                                     raw=raw.iloc[i] if raw is not None else np.nan,
                                     day=ts.iloc[i].normalize(), year=ts.iloc[i].year,
                                     ret=r, ex=r - drift[(coin, h)]))
    d = pd.DataFrame(rows)

    def slope(g):
        if len(g) < 10:
            return pd.Series(dict(n=len(g), slope=np.nan, t=np.nan, mean_ex=g["ex"].mean()))
        x = g["f"] - g["f"].mean(); y = g["ex"]
        b1 = (x * y).sum() / (x * x).sum()
        e = y - y.mean() - b1 * x
        s = (x * e).groupby(g["day"]).sum()
        se = np.sqrt((s ** 2).sum()) / (x * x).sum()
        return pd.Series(dict(n=len(g), slope=b1, t=b1 / se, mean_ex=y.mean()))

    out["by horizon"] = d.groupby("h").apply(slope)
    d5 = d[d.h == 5].copy()
    out["h5 by coin"] = d5.groupby("coin").apply(slope)
    out["h5 by year"] = d5.groupby("year").apply(slope)
    d5["side"] = np.where(d5.f > 0, "up day", "down day")
    out["h5 by sign of day"] = d5.groupby("side").apply(slope)
    d5["q"] = pd.qcut(d5.f, 5, labels=False)
    out["h5 by forecast quintile"] = d5.groupby("q").agg(n=("ex", "size"), f=("f", "mean"),
                                                         mean_ex=("ex", "mean"), mean_ret=("ret", "mean"),
                                                         sd=("ex", "std"))
    out["h5 by |f| tercile"] = d5.assign(a=pd.qcut(d5.f.abs(), 3, labels=False)).groupby(["a", "side"]).agg(
        n=("ex", "size"), mean_ex=("ex", "mean"))
    d10 = d[d.h == 10].copy(); d10["side"] = np.where(d10.f > 0, "up", "down")
    out["h10 by sign"] = d10.groupby("side").apply(slope)
    out["h3 by sign"] = d[d.h == 3].assign(side=lambda x: np.where(x.f > 0, "up", "down")).groupby("side").apply(slope)
    return out
