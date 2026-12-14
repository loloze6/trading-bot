def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    drift = {}
    for coin, wins in data["bars"].items():
        for H in (1, 3, 5, 10):
            allr = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - H, H):
                    allr.append(c[i + H] / c[i] - 1)
            drift[(coin, H)] = (np.mean(allr), np.std(allr)) if allr else (np.nan, np.nan)
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; r = c.pct_change()
            sd = r.rolling(20).std(); z = r / sd
            vr = b["volume"] / b["volume"].shift(1).rolling(20).mean()
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            clv = (c - b["low"]) / rng
            upw = (b["high"] - np.maximum(c, b["open"])) / rng
            r20z = (c / c.shift(20) - 1) / (sd * np.sqrt(20))
            reg = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            ts = pd.to_datetime(b["timestamp"])
            for i in range(len(b)):
                if not reg.iloc[i] or pd.isna(z.iloc[i]):
                    continue
                d = dict(coin=coin, win=w, day=ts.iloc[i].normalize(), z=z.iloc[i], vr=vr.iloc[i],
                         clv=clv.iloc[i], upw=upw.iloc[i], r20z=r20z.iloc[i])
                for H in (1, 3, 5, 10):
                    if i + H < len(b):
                        f = c.iloc[i + H] / c.iloc[i] - 1
                        d["un%d" % H] = -(f - drift[(coin, H)][0])
                        d["s%d" % H] = d["un%d" % H] / drift[(coin, H)][1]
                rows.append(d)
    d = pd.DataFrame(rows)
    def summ(g, H):
        col = "un%d" % H
        g = g.dropna(subset=[col])
        if len(g) < 3:
            return pd.Series(dict(n=len(g), days=np.nan, short_unusual=np.nan, t_day=np.nan, strength=np.nan))
        dy = g.groupby("day")[col].sum()
        m = g[col].mean()
        # day-summed t: mean of per-day sums / se, scaled
        se = dy.std(ddof=1) * np.sqrt(len(dy)) / len(g)
        return pd.Series(dict(n=len(g), days=len(dy), short_unusual=m, t_day=m / se if se else np.nan, strength=g["s%d" % H].mean()))
    # all regime bars, overlapping, by z bins, per horizon
    bins = [-np.inf, -2, -1, 0, 1, 2, np.inf]
    for H in (1, 3, 5, 10):
        out["all bars by z, H=%d (short side)" % H] = d.groupby(pd.cut(d["z"], bins)).apply(lambda g: summ(g, H))
    sig = d[d["z"] >= 1.5]
    for H in (1, 3, 5):
        dd = sig.dropna(subset=["vr"])
        out["z>=1.5 by vr halves H=%d" % H] = dd.groupby(pd.qcut(dd["vr"], 2)).apply(lambda g: summ(g, H))
        dd = sig.dropna(subset=["clv"])
        out["z>=1.5 by clv halves H=%d" % H] = dd.groupby(pd.qcut(dd["clv"], 2)).apply(lambda g: summ(g, H))
        dd = sig.dropna(subset=["r20z"])
        out["z>=1.5 by r20z halves H=%d" % H] = dd.groupby(pd.qcut(dd["r20z"], 2)).apply(lambda g: summ(g, H))
    # r20z across all regime bars at H=3,10
    for H in (3, 10):
        dd = d.dropna(subset=["r20z"])
        out["all bars by r20z quintile H=%d" % H] = dd.groupby(pd.qcut(dd["r20z"], 5)).apply(lambda g: summ(g, H))
    # book: daily returns on regime days around worst/best
    bk = []
    for coin, wins in data["days"].items():
        for w, dy in wins.items():
            bk.append(dy.assign(coin=coin, win=w))
    bk = pd.concat(bk)
    out["book daily return stats"] = bk["book_return"].describe()
    return out
