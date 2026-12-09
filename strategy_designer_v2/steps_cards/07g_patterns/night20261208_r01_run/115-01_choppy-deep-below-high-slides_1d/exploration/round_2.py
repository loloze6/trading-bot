def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            hi30 = c.rolling(30, min_periods=30).max()
            hi60 = c.rolling(60, min_periods=60).max()
            depth = c / hi30 - 1
            depth60 = c / hi60 - 1
            ret1 = c.pct_change()
            vol30 = ret1.rolling(30, min_periods=20).std()
            r10p = c / c.shift(10) - 1
            ts = pd.to_datetime(b["timestamp"])
            fc = b["forecast"].astype(float)
            for h in (10,):
                fwd = c.shift(-h) / c - 1
                for i in range(0, len(b), h):
                    if np.isnan(fwd.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=int(w[1:]), day=ts.iloc[i].normalize(),
                                     trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i],
                                     depth=depth.iloc[i], depth60=depth60.iloc[i],
                                     dz=depth.iloc[i] / (vol30.iloc[i] * np.sqrt(30)) if vol30.iloc[i] > 0 else np.nan,
                                     r10z=r10p.iloc[i] / (vol30.iloc[i] * np.sqrt(10)) if vol30.iloc[i] > 0 else np.nan,
                                     fc=fc.iloc[i], fwd=fwd.iloc[i]))
    df = pd.DataFrame(rows)
    df["drift"] = df.groupby("coin")["fwd"].transform("mean")
    df["ex"] = df["fwd"] - df["drift"]

    def summ(g):
        ds = g.groupby("day")["ex"].sum()
        n = len(ds)
        t = ds.mean() / (ds.std(ddof=1) / np.sqrt(n)) if n > 2 else np.nan
        return pd.Series(dict(n=len(g), days=n, ex_mean=g["ex"].mean(), t_day=t))

    out = {}
    ch = df[df.trend == "choppy"].dropna(subset=["depth"]).copy()
    # pooled raw depth bins
    ch["dbin"] = pd.cut(ch["depth"], [-1, -0.30, -0.20, -0.12, -0.06, -0.0001, 0.0001])
    out["choppy h10 by raw depth bin"] = ch.groupby("dbin").apply(summ)
    ch["dzbin"] = pd.cut(ch["dz"], [-np.inf, -1.5, -1.0, -0.5, -0.0001, 0.0001])
    out["choppy h10 by vol-scaled depth"] = ch.groupby("dzbin").apply(summ)
    ch["fbin"] = pd.cut(ch["fc"], [-20.01, -10, -2, -0.01, 0.01])
    out["choppy h10 by forecast"] = ch.groupby("fbin").apply(summ)
    ch["d60bin"] = pd.cut(ch["depth60"], [-1, -0.35, -0.2, -0.1, 0.0001])
    out["choppy h10 by 60d depth"] = ch.dropna(subset=["depth60"]).groupby("d60bin").apply(summ)
    # robustness of deepest: per-coin quintile 0, halves and coins
    ch["dq"] = ch.groupby("coin")["depth"].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False))
    ch["half"] = np.where(ch.w <= 9, "w1-9", "w10-18")
    out["choppy deepest quintile by half"] = ch.groupby(["half", ch.dq == 0]).apply(summ)
    out["choppy deepest quintile by coin"] = ch[ch.dq == 0].groupby("coin").apply(summ)
    # rank correlation depth vs ex in choppy, by agitation
    rc = {}
    for a, g in ch.groupby("agit"):
        r, p = __import__("scipy").stats.spearmanr(g["depth"], g["ex"])
        rc[a] = (len(g), r, p)
    r, p = __import__("scipy").stats.spearmanr(ch["depth"], ch["ex"])
    rc["all"] = (len(ch), r, p)
    out["choppy spearman depth vs ex"] = pd.DataFrame(rc, index=["n", "rho", "p"]).T
    # 10-day prior move in choppy
    ch["r10bin"] = pd.cut(ch["r10z"], [-np.inf, -1.5, -0.5, 0.5, 1.5, np.inf])
    out["choppy h10 by prior 10d move z"] = ch.groupby("r10bin").apply(summ)

    # weekday next-day return by trend
    dl = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            dl.append(pd.DataFrame(dict(wd=pd.to_datetime(b["timestamp"]).dt.weekday, trend=b["regime_trend"],
                                        half=np.where(int(w[1:]) <= 9, "w1-9", "w10-18"), nxt=c.shift(-1) / c - 1)))
    dl = pd.concat(dl).dropna(subset=["nxt"])
    dl["late"] = dl.wd.isin([1, 3, 4])
    g = dl.groupby(["half", "late"])["nxt"]
    out["next-day Tue/Thu/Fri vs other by half"] = pd.DataFrame(dict(n=g.size(), mean=g.mean(), t=g.mean() / (g.std() / np.sqrt(g.size()))))
    g = dl[dl.trend != "unknown"].groupby(["trend", "late"])["nxt"]
    out["next-day Tue/Thu/Fri vs other by trend"] = pd.DataFrame(dict(n=g.size(), mean=g.mean(), t=g.mean() / (g.std() / np.sqrt(g.size()))))
    return out
