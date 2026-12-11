def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [1, 3]
    drift = {}
    rows = []
    for coin, wins in data["bars"].items():
        for h in H:
            vals = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    vals.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = np.mean(vals) if vals else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; hi = b["high"]; lo = b["low"]; op = b["open"]
            r = c.pct_change()
            s30 = r.rolling(30, min_periods=20).std()
            z = r / s30
            prior5 = c / c.shift(5) - 1
            prior20 = c / c.shift(20) - 1
            dist_hi30 = c / hi.rolling(30, min_periods=20).max() - 1
            rng = (hi - lo).replace(0, np.nan)
            clv = (c - lo) / rng
            upwick = (hi - np.maximum(c, op)) / c / s30
            vr = b["volume"] / b["volume"].rolling(30, min_periods=20).mean()
            day = pd.to_datetime(b["timestamp"]).dt.floor("D")
            for i in range(len(b)):
                if not (b.loc[i, "regime_trend"] == "falling" and b.loc[i, "regime_agitation"] == "agitated"):
                    continue
                if np.isnan(z.iloc[i]) or z.iloc[i] <= 0:
                    continue
                d = {"coin": coin, "w": w, "pos": i, "z": z.iloc[i], "day": day.iloc[i],
                     "prior5": prior5.iloc[i] / s30.iloc[i], "prior20": prior20.iloc[i] / s30.iloc[i],
                     "dhi30": dist_hi30.iloc[i] / s30.iloc[i], "clv": clv.iloc[i],
                     "upwick": upwick.iloc[i], "vr": vr.iloc[i]}
                for h in H:
                    d["f%d" % h] = (c.iloc[i + h] / c.iloc[i] - 1 - drift[(coin, h)]) if i + h < len(b) else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    out = {}
    def clus_t(x, days):
        x = pd.Series(x.values, index=days.values).dropna()
        if len(x) < 3: return np.nan
        dev = (x - x.mean()).groupby(level=0).sum()
        se = np.sqrt((dev ** 2).sum()) / len(x)
        return x.mean() / se
    def summ(g):
        res = {}
        for h in H:
            gg = g if h == 1 else g[g["pos"] % h == 0]
            x = gg["f%d" % h]
            res["n%d" % h] = x.notna().sum()
            res["mean%d%%" % h] = 100 * x.mean()
            res["t%d" % h] = clus_t(x, gg["day"])
        return pd.Series(res)
    for v in ["z", "prior5", "prior20", "dhi30", "clv", "upwick", "vr"]:
        q = pd.qcut(df[v], 3, labels=["low", "mid", "high"], duplicates="drop")
        out["up days by tercile of " + v] = df.groupby(q, observed=True).apply(summ)
    sp = {}
    for v in ["z", "prior5", "prior20", "dhi30", "clv", "upwick", "vr"]:
        for h in H:
            x = df[[v, "f%d" % h]].dropna()
            sp["%s vs f%d" % (v, h)] = stats.spearmanr(x[v], x["f%d" % h])[0]
    out["spearman (up days)"] = pd.Series(sp)
    out["all up days"] = summ(df)
    return out
