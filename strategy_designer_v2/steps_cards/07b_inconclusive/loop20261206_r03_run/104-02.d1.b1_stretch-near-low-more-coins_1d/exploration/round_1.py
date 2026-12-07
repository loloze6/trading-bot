def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        allr = {h: [] for h in (1, 3, 5, 10)}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(c)
            for h in allr:
                for i in range(0, n - h, h):
                    allr[h].append(c[i + h] / c[i] - 1)
            hi3 = b["high"].rolling(3).max(); lo3 = b["low"].rolling(3).min()
            loc = (b["close"] - lo3) / (hi3 - lo3)
            ret = b["close"].pct_change()
            sd20 = ret.rolling(20).std()
            stretch = (hi3 - lo3) / b["close"] / sd20
            ra = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            for i in range(0, n - 5, 5):
                if not ra.iloc[i] or pd.isna(stretch.iloc[i]):
                    continue
                r = {"coin": coin, "win": w, "year": b["timestamp"].iloc[i].year if hasattr(b["timestamp"].iloc[i], "year") else pd.to_datetime(b["timestamp"].iloc[i]).year,
                     "fc": b["forecast"].iloc[i], "loc": loc.iloc[i], "stretch": stretch.iloc[i]}
                for h in (1, 3, 5, 10):
                    r["r%d" % h] = c[i + h] / c[i] - 1 if i + h < n else np.nan
                rows.append(r)
        drift[coin] = {h: np.mean(v) if v else np.nan for h, v in allr.items()}
    df = pd.DataFrame(rows)
    for h in (1, 3, 5, 10):
        df["x%d" % h] = df["r%d" % h] - df["coin"].map(lambda k: drift[k][h])
    act = df[df.fc > 0].copy()
    out = {}
    def summ(g):
        return pd.Series({"n": len(g), "x5": g.x5.mean(), "t5": g.x5.mean() / (g.x5.std() / np.sqrt(len(g))) if len(g) > 2 else np.nan, "x10": g.x10.mean(), "x1": g.x1.mean(), "fc": g.fc.mean()})
    act["fq"] = pd.qcut(act.fc, 5, labels=False, duplicates="drop")
    out["active by forecast quintile"] = act.groupby("fq").apply(summ)
    act["sq"] = pd.qcut(act.stretch, 5, labels=False)
    out["active by raw stretch quintile"] = act.groupby("sq").apply(summ)
    out["active by coin"] = act.groupby("coin").apply(summ)
    out["active by window"] = act.groupby("win").apply(summ)
    df["half"] = np.where(df["loc"] < 0.5, "low", "high")
    df["sq"] = pd.qcut(df.stretch, 5, labels=False)
    out["all RA grid: half x stretch quintile x5"] = df.pivot_table(index="sq", columns="half", values="x5", aggfunc="mean")
    out["all RA grid: half x stretch quintile n"] = df.pivot_table(index="sq", columns="half", values="x5", aggfunc="count")
    df["lq"] = pd.cut(df["loc"], [-0.01, 0.2, 0.4, 0.6, 0.8, 1.01])
    out["all RA grid by loc bucket"] = df.groupby("lq").apply(summ)
    sl = {}
    for h in (1, 3, 5, 10):
        for name, g in (("active", act), ("allRA", df)):
            g2 = g.dropna(subset=["x%d" % h])
            x = g2.fc if name == "active" else g2.stretch
            lr = stats.linregress(x, g2["x%d" % h])
            sl[(name, h)] = {"slope_t": lr.slope / lr.stderr, "n": len(g2), "mean": g2["x%d" % h].mean()}
    out["slopes by horizon"] = pd.DataFrame(sl).T
    return out
