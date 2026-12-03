def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    hold = {}
    for coin, wins in data["bars"].items():
        for h in (1, 2, 3, 5, 10):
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
            dirn = np.sign(b["close"] - b["open"])
            reg = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            c = b["close"].values; n = len(b)
            ts = pd.to_datetime(b["timestamp"])
            fc = b["forecast"].values
            for h in (1, 2, 3, 5, 10):
                for i in range(0, n - h, h):
                    if not reg.iloc[i] or np.isnan(x5.iloc[i]):
                        continue
                    fr = c[i + h] / c[i] - 1
                    rows.append(dict(coin=coin, w=w, h=h, day=ts.iloc[i].normalize(), year=ts.iloc[i].year,
                                     lx5=np.log(x5.iloc[i]), lx20=np.log(x20.iloc[i]) if x20.iloc[i] > 0 else np.nan,
                                     dirn=dirn.iloc[i], ex=fr - hold[(coin, h)], tot=fr, fc=fc[i]))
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
    out["slope ex on log x5, by h"] = df.groupby("h").apply(lambda s: clslope(s, "lx5"))
    out["slope ex on log x20, by h"] = df.groupby("h").apply(lambda s: clslope(s, "lx20"))
    out["slope ex on forecast, by h"] = df.groupby("h").apply(lambda s: clslope(s, "fc"))
    d1 = df[df.h == 1]
    out["h1 slope log x5 by coin"] = d1.groupby("coin").apply(lambda s: clslope(s, "lx5"))
    out["h1 slope log x5 by year"] = d1.groupby("year").apply(lambda s: clslope(s, "lx5"))
    out["h1 slope log x5 by close dir"] = d1.groupby("dirn").apply(lambda s: clslope(s, "lx5"))
    d1 = d1.assign(above=d1.lx5 > 0)
    out["h1 and h2 total % above/below usual"] = df.assign(above=df.lx5 > 0).query("h in [1,2,5]").groupby(["h", "above"])[["tot", "ex"]].mean() * 100
    out["h1 slope log x5 above-usual days only"] = clslope(d1[d1.above], "lx5")
    out["h1 slope log x5 below-usual days only"] = clslope(d1[~d1.above], "lx5")
    out["fc vs lx5 spearman (h1 grid)"] = stats.spearmanr(d1.fc, d1.lx5)[0]
    out["share fc>0 when lx5>0"] = float((d1[d1.lx5 > 0].fc > 0).mean())
    return out
