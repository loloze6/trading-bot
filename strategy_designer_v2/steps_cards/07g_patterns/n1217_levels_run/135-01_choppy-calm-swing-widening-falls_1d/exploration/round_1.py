def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 10
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            v10 = r.rolling(10).std()
            v90 = r.rolling(90, min_periods=60).std()
            ratio = v10 / v90 - 1
            ret10p = c / c.shift(10) - 1
            ret1 = r
            fwd = c.shift(-H) / c - 1
            fwd3 = c.shift(-3) / c - 1
            reg = b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str)
            wd = pd.to_datetime(b["timestamp"]).dt.weekday
            for i in range(0, len(b), H):
                if i + H >= len(b):
                    break
                rows.append(dict(coin=coin, win=w, i=i, ratio=ratio.iloc[i], past10=ret10p.iloc[i],
                                 past10z=ret10p.iloc[i] / (v90.iloc[i] * np.sqrt(10)) if v90.iloc[i] > 0 else np.nan,
                                 fwd=fwd.iloc[i], reg=reg.iloc[i], fc=b["forecast"].iloc[i],
                                 v90=v90.iloc[i], wd=wd.iloc[i]))
    d = pd.DataFrame(rows)
    drift = d.groupby("coin")["fwd"].mean()
    d["ex"] = d["fwd"] - d["coin"].map(drift)
    d = d.dropna(subset=["ratio", "ex"])
    out = {}
    def tt(x):
        x = x.dropna()
        if len(x) < 3: return (len(x), np.nan, np.nan)
        return (len(x), x.mean(), x.mean() / (x.std() / np.sqrt(len(x))))
    # ratio quintiles by regime
    d["rq"] = d.groupby("reg")["ratio"].transform(lambda s: pd.qcut(s, 3, labels=False, duplicates="drop"))
    g = d.groupby(["reg", "rq"])["ex"].apply(lambda s: pd.Series(tt(s), index=["n", "mean", "t"])).unstack()
    out["ex by regime x ratio tercile"] = g
    # slope by regime
    sl = {}
    for reg, s in d.groupby("reg"):
        if len(s) > 20:
            lr = stats.linregress(s["ratio"], s["ex"])
            sl[reg] = dict(n=len(s), slope=lr.slope, t=lr.slope / lr.stderr)
    out["slope ex on ratio by regime"] = pd.DataFrame(sl).T
    # in choppy calm: widening split by direction of past 10 days
    cc = d[d["reg"] == "choppy calm"].copy()
    cc["wide"] = cc["ratio"] > 0
    cc["up"] = cc["past10"] > 0
    out["choppy calm: wide x past10 sign"] = cc.groupby(["wide", "up"])["ex"].apply(lambda s: pd.Series(tt(s), index=["n", "mean", "t"])).unstack()
    # signed: ratio * sign(past10) regression in choppy calm and all
    for name, s in [("cc", cc), ("all", d)]:
        s = s.dropna(subset=["past10z"])
        x = s["ratio"].clip(lower=0) * np.sign(s["past10"])
        lr = stats.linregress(x, s["ex"])
        out[f"{name}: slope ex on wide*sign(past10)"] = f"n={len(s)} slope={lr.slope:.4f} t={lr.slope/lr.stderr:.2f}"
        lr = stats.linregress(s["past10z"], s["ex"])
        out[f"{name}: slope ex on past10z"] = f"n={len(s)} slope={lr.slope:.4f} t={lr.slope/lr.stderr:.2f}"
    out["choppy calm by window count/mean ex for wide"] = cc[cc.wide].groupby("win")["ex"].agg(["count", "mean"])
    out["ex by regime"] = d.groupby("reg")["ex"].apply(lambda s: pd.Series(tt(s), index=["n", "mean", "t"])).unstack()
    return out
