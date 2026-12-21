def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    H = [1, 3, 5, 10, 20]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        allr = {h: [] for h in H}
        for w, df in wins.items():
            c = df["close"].values
            n = len(c)
            for h in H:
                for i in range(0, n - h, h):
                    allr[h].append(c[i + h] / c[i] - 1)
        drift[coin] = {h: (np.mean(allr[h]) if allr[h] else np.nan) for h in H}
        for w, df in wins.items():
            c = df["close"].values
            f = df["forecast"].values
            n = len(c)
            ts = pd.to_datetime(df["timestamp"])
            for i in range(0, n, 5):
                if not (f[i] > 0):
                    continue
                r = {"coin": coin, "win": w, "f": f[i], "day": ts.iloc[i].normalize(),
                     "year": ts.iloc[i].year, "trend": df["regime_trend"].iloc[i],
                     "agit": df["regime_agitation"].iloc[i]}
                for h in H:
                    if i + h < n:
                        r["x%d" % h] = c[i + h] / c[i] - 1 - drift[coin][h]
                        r["t%d" % h] = c[i + h] / c[i] - 1
                    else:
                        r["x%d" % h] = np.nan
                        r["t%d" % h] = np.nan
                rows.append(r)
    d = pd.DataFrame(rows)

    def tstat(s):
        s = s.dropna()
        if len(s) < 3:
            return np.nan
        return s.mean() / (s.std(ddof=1) / np.sqrt(len(s)))

    def summ(g, col="x5"):
        return pd.Series({"n": g[col].notna().sum(), "mean": g[col].mean(),
                          "wmean": (g[col] * g["f"]).sum() / g.loc[g[col].notna(), "f"].sum(),
                          "t": tstat(g[col])})

    out = {}
    hz = {}
    for h in H:
        x = d["x%d" % h]
        dd = d.loc[x.notna()]
        daysum = dd.groupby("day")["x%d" % h].sum()
        hz["h%d" % h] = {"n": x.notna().sum(), "mean_excess": x.mean(),
                         "wmean_excess": (x * d["f"]).sum() / d.loc[x.notna(), "f"].sum(),
                         "t_day": tstat(daysum), "mean_total": d["t%d" % h].mean()}
    out["by_horizon"] = pd.DataFrame(hz).T
    out["by_coin"] = d.groupby("coin").apply(summ)
    out["by_window"] = d.groupby("win").apply(summ)
    out["by_trend"] = d.groupby("trend").apply(summ)
    out["by_agit"] = d.groupby("agit").apply(summ)
    out["by_trend_agit"] = d.groupby(["trend", "agit"]).apply(summ)
    d["tercile"] = pd.qcut(d["f"].rank(method="first"), 3, labels=["low", "mid", "high"])
    out["by_tercile"] = d.groupby("tercile").apply(summ)
    out["by_tercile_h10"] = d.groupby("tercile").apply(lambda g: summ(g, "x10"))
    out["by_year"] = d.groupby("year").apply(summ)
    return out
