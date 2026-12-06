def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    drift = {}
    for coin, ws in data["bars"].items():
        for h in (1, 2, 3, 5):
            vals = []
            for w, b in ws.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    vals.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = np.mean(vals) if vals else np.nan
    allrows = {}
    for h in (1, 2, 3, 5):
        rows = []
        for coin, ws in data["bars"].items():
            for w, b in ws.items():
                b = b.reset_index(drop=True)
                c = b["close"]
                r10 = c / c.shift(10) - 1
                r5 = c / c.shift(5) - 1
                dd = c / c.rolling(30).max() - 1
                sd = c.pct_change().rolling(30).std()
                ts = pd.to_datetime(b["timestamp"])
                n = len(b)
                for i in range(0, n - h, h):
                    if b.loc[i, "regime_trend"] == "rising" and b.loc[i, "regime_agitation"] == "agitated":
                        fwd = c[i + h] / c[i] - 1 - drift[(coin, h)]
                        rows.append(dict(coin=coin, win=w, year=ts[i].year, day=ts[i].normalize(),
                                         r10=r10[i], r5=r5[i], dd=dd[i], sd=sd[i],
                                         z10=r10[i] / (sd[i] * np.sqrt(10)) if sd[i] > 0 else np.nan,
                                         zdd=dd[i] / (sd[i] * np.sqrt(10)) if sd[i] > 0 else np.nan,
                                         fc=b.loc[i, "forecast"], s=-fwd))
        allrows[h] = pd.DataFrame(rows)

    def clus(g):
        g = g.dropna(subset=["s"])
        m = g["s"].mean()
        dev = (g["s"] - m).groupby(g["day"]).sum()
        nd = len(dev)
        se = np.sqrt((dev ** 2).sum()) / len(g) if nd > 1 else np.nan
        return pd.Series({"n": len(g), "days": nd, "short_gain": m, "t_day": m / se if se else np.nan})

    for h in (1, 2, 3, 5):
        d = allrows[h]
        out[f"h{h} n"] = len(d)
        for var in ("r10", "dd", "zdd", "z10"):
            z = d.dropna(subset=[var]).copy()
            z["q"] = pd.qcut(z[var], 4, labels=False)
            out[f"h{h} by {var} quartile"] = z.groupby("q").apply(clus)
        out[f"h{h} spearman vs short gain"] = pd.Series({v: stats.spearmanr(d[[v, "s"]].dropna()[v], d[[v, "s"]].dropna()["s"])[0] for v in ("r10", "r5", "dd", "zdd", "z10", "sd")})
    d = allrows[5]
    neg = d[d["fc"] < 0].copy()
    neg["fq"] = pd.qcut(neg["fc"].abs(), 2, labels=["small", "large"])
    out["h5 forecast<0 by |fc| half"] = neg.groupby("fq").apply(clus)
    out["h5 r10<0 vs forecast<0 overlap"] = pd.Series({"r10<0": int((d["r10"] < 0).sum()), "fc<0": int((d["fc"] < 0).sum()), "both": int(((d["r10"] < 0) & (d["fc"] < 0)).sum())})
    d3 = allrows[3]
    lowdd = d3[d3["dd"] <= d3["dd"].quantile(0.25)]
    out["h3 deepest-dd quartile by coin"] = lowdd.groupby("coin").apply(clus)
    out["h3 deepest-dd quartile by year"] = lowdd.groupby("year").apply(clus)
    neg3 = d3[d3["dd"] < 0].copy()
    neg3["half"] = pd.qcut(neg3["dd"], 2, labels=["deep", "shallow"])
    out["h3 dd split halves"] = neg3.groupby("half").apply(clus)
    return out
