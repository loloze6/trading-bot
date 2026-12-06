def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    drift = {}
    for coin, ws in data["bars"].items():
        # normal drift per horizon: non-overlapping grid over all windows
        for h in (1, 3, 5, 10):
            vals = []
            for w, b in ws.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    vals.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = np.mean(vals) if vals else np.nan
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            v = b["volume"]
            r10 = c / c.shift(10) - 1
            r20 = c / c.shift(20) - 1
            r3 = c / c.shift(3) - 1
            vol30 = v.rolling(30).sum()
            vratio = np.log(vol30 / vol30.shift(30))
            sd = c.pct_change().rolling(30).std()
            dd = c / c.rolling(30).max() - 1
            ts = pd.to_datetime(b["timestamp"])
            for h in (1, 3, 5, 10):
                fwd = c.shift(-h) / c - 1
                b[f"f{h}"] = fwd - drift[(coin, h)]
            n = len(b)
            for i in range(0, n - 5, 5):
                if b.loc[i, "regime_trend"] == "rising" and b.loc[i, "regime_agitation"] == "agitated":
                    rows.append(dict(coin=coin, win=w, year=ts[i].year, day=ts[i].normalize(),
                                     r10=r10[i], r20=r20[i], r3=r3[i], vratio=vratio[i],
                                     sd=sd[i], dd=dd[i], fc=b.loc[i, "forecast"],
                                     f1=b.loc[i, "f1"], f3=b.loc[i, "f3"], f5=b.loc[i, "f5"],
                                     f10=b.loc[i, "f10"]))
    df = pd.DataFrame(rows)
    out["n grid cases rising agitated"] = len(df)

    def summ(g, col="f5"):
        x = g[col].dropna()
        # short-side gain = -x
        s = -x
        t = s.mean() / (s.std() / np.sqrt(len(s))) if len(s) > 2 else np.nan
        return pd.Series({"n": len(s), "short_gain_mean": s.mean(), "t": t})

    d = df.dropna(subset=["r10"]).copy()
    d["r10q"] = pd.qcut(d["r10"], 5, labels=False)
    out["by r10 quintile (short gain, f5)"] = d.groupby("r10q").apply(summ)
    out["r10 quintile bounds"] = d.groupby("r10q")["r10"].agg(["min", "max"])
    for h in ("f1", "f3", "f10"):
        out[f"by r10 quintile {h}"] = d.groupby("r10q").apply(lambda g: summ(g, h))
    # spearman correlations of situation with fwd (sign: positive = higher value -> higher fwd)
    cors = {}
    for s in ("r3", "r10", "r20", "vratio", "sd", "dd"):
        for h in ("f1", "f3", "f5", "f10"):
            z = df[[s, h]].dropna()
            if len(z) > 20:
                r, p = stats.spearmanr(z[s], z[h])
                cors[(s, h)] = r
    out["spearman situation vs fwd excess"] = pd.Series(cors).unstack()
    v = df.dropna(subset=["vratio"]).copy()
    v["vq"] = pd.qcut(v["vratio"], 5, labels=False)
    out["by volume-ratio quintile f5"] = v.groupby("vq").apply(summ)
    out["by volume-ratio quintile f10"] = v.groupby("vq").apply(lambda g: summ(g, "f10"))
    neg = d[d["r10"] < 0]
    out["neg r10 by coin f5"] = neg.groupby("coin").apply(summ)
    out["neg r10 by year f5"] = neg.groupby("year").apply(summ)
    out["all RA by coin f5"] = df.groupby("coin").apply(summ)
    out["all RA by year f5"] = df.groupby("year").apply(summ)
    return out
