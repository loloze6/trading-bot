def explore(data):
    import numpy as np, pandas as pd
    hold = {}
    for coin, wins in data["bars"].items():
        for h in (2, 5):
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            hold[(coin, h)] = np.mean(rs)
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            rng = (b["high"] - b["low"]) / b["close"]
            x5 = rng / rng.shift(1).rolling(5).mean()
            x20 = rng / rng.shift(1).rolling(20).mean()
            reg = ((b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")).values
            c = b["close"].values; n = len(b)
            ts = pd.to_datetime(b["timestamp"])
            for h in (2, 5):
                for off in range(h):
                    for i in range(off, n - h, h):
                        if not reg[i] or np.isnan(x5.iloc[i]):
                            continue
                        fr = c[i + h] / c[i] - 1
                        rows.append(dict(coin=coin, w=w, h=h, off=off, day=ts.iloc[i].normalize(), year=ts.iloc[i].year,
                                         lx5=np.log(x5.iloc[i]),
                                         lx20=np.log(x20.iloc[i]) if x20.iloc[i] > 0 else np.nan,
                                         ex=fr - hold[(coin, h)], tot=fr))
    df = pd.DataFrame(rows)
    def clslope(s, xcol):
        s = s.dropna(subset=[xcol, "ex"])
        if len(s) < 10: return pd.Series({"n": len(s)})
        x = s[xcol].values; y = s["ex"].values
        xm = x - x.mean(); beta = (xm * (y - y.mean())).sum() / (xm ** 2).sum()
        res = y - y.mean() - beta * xm
        sc = pd.Series(xm * res).groupby(s["day"].values).sum()
        G = len(sc); se = np.sqrt((sc ** 2).sum() * G / (G - 1)) / (xm ** 2).sum()
        return pd.Series({"n": len(s), "days": G, "slope%": beta * 100, "t": beta / se})
    out = {}
    out["slope log x5 by h and grid offset"] = df.groupby(["h", "off"]).apply(lambda s: clslope(s, "lx5"))
    out["slope log x20 by h and grid offset"] = df.groupby(["h", "off"]).apply(lambda s: clslope(s, "lx20"))
    d = df[df.off == 0]
    out["slope log x5 by h, coin"] = d.groupby(["h", "coin"]).apply(lambda s: clslope(s, "lx5"))
    out["slope log x5 by h, year"] = d.groupby(["h", "year"]).apply(lambda s: clslope(s, "lx5"))
    out["slope log x5 by h, above/below usual"] = d.assign(above=d.lx5 > 0).groupby(["h", "above"]).apply(lambda s: clslope(s, "lx5"))
    dd = df.copy()
    dd["q"] = dd.groupby(["h"])["lx5"].transform(lambda s: pd.qcut(s, 5, labels=False))
    out["all offsets: total and excess % by quintile of log x5"] = dd.groupby(["h", "q"])[["tot", "ex"]].mean() * 100
    return out
