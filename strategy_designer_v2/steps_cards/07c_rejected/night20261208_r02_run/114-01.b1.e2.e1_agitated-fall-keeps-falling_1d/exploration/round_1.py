def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values.astype(float)
            lr = np.diff(np.log(c), prepend=np.nan)
            n = len(c)
            for h in (7, 14, 28):
                for t in range(0, n - h, h):
                    fwd = c[t + h] / c[t] - 1
                    past = c[t] / c[t - 28] - 1 if t >= 28 else np.nan
                    if t >= 28:
                        s = np.nansum(np.abs(lr[t - 27:t + 1]))
                        er = abs(np.log(c[t] / c[t - 28])) / s if s > 0 else np.nan
                        vol = np.nanstd(lr[t - 27:t + 1])
                    else:
                        er = np.nan; vol = np.nan
                    rows.append(dict(coin=coin, w=w, h=h, day=str(b["timestamp"].iloc[t])[:10],
                                     year=str(b["timestamp"].iloc[t])[:4], fwd=fwd, past=past, er=er,
                                     vol=vol, ag=b["regime_agitation"].iloc[t], tr=b["regime_trend"].iloc[t]))
    df = pd.DataFrame(rows)
    df["drift"] = df.groupby(["coin", "h"])["fwd"].transform("mean")
    df["ex"] = df["fwd"] - df["drift"]
    d = df.dropna(subset=["past", "er"]).copy()
    d["sgn"] = np.sign(d["past"])
    d["cont"] = d["ex"] * d["sgn"]   # excess in the past move's direction
    d["side"] = np.where(d["past"] < 0, "fall", "rise")
    d["z"] = d["past"] / (d["vol"] * np.sqrt(28))

    def tday(g, col):
        s = g.groupby("day")[col].sum()
        m = g[col].mean()
        se = s.std(ddof=1) / len(g) * np.sqrt(len(s)) if len(s) > 1 else np.nan
        return pd.Series(dict(n=len(g), days=len(s), mean=m, t=m / se if se else np.nan))

    out = {}
    out["cont by h, agitation, side"] = d.groupby(["h", "ag", "side"]).apply(lambda g: tday(g, "cont")).round(4)
    d["erq"] = d.groupby("h")["er"].transform(lambda x: pd.qcut(x, 3, labels=["jumpy", "mid", "smooth"]))
    out["cont by h, smoothness"] = d.groupby(["h", "erq"]).apply(lambda g: tday(g, "cont")).round(4)
    out["cont agitated by h, smoothness"] = d[d.ag == "agitated"].groupby(["h", "erq"]).apply(lambda g: tday(g, "cont")).round(4)
    out["cont h28 by trend, side"] = d[d.h == 28].groupby(["tr", "side"]).apply(lambda g: tday(g, "cont")).round(4)
    out["cont h14 by coin"] = d[d.h == 14].groupby("coin").apply(lambda g: tday(g, "cont")).round(4)
    out["cont h14 by year"] = d[d.h == 14].groupby("year").apply(lambda g: tday(g, "cont")).round(4)
    # graded: slope of ex on z * er (smooth-weighted signed move)
    res = {}
    for h in (7, 14, 28):
        g = d[d.h == h]
        for nm, x in [("z", g["z"]), ("z*er", g["z"] * g["er"]), ("past", g["past"])]:
            r = stats.spearmanr(x, g["ex"], nan_policy="omit")
            res[(h, nm)] = round(r.correlation, 4)
    out["spearman ex vs signal"] = pd.Series(res)
    d["zq"] = d.groupby("h")["z"].transform(lambda x: pd.qcut(x, 5, labels=False))
    out["ex by h, z quintile"] = d.groupby(["h", "zq"]).apply(lambda g: tday(g, "ex")).round(4)
    return out
