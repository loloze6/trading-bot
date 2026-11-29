def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    H = [1, 3, 5, 10]
    for coin, ws in data["bars"].items():
        for w, df in ws.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            c = df["close"].astype(float)
            low30 = c.rolling(30, min_periods=30).min()
            D = (c / low30 - 1) * 100
            r60 = (c / c.shift(60) - 1) * 100
            r30 = (c / c.shift(30) - 1) * 100
            yr = pd.to_datetime(df["timestamp"]).dt.year
            n = len(df)
            for h in H:
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, n, h)
                rows.append(pd.DataFrame({"coin": coin, "w": w, "h": h, "D": D.values[idx],
                                          "r60": r60.values[idx], "r30": r30.values[idx],
                                          "fwd": fwd.values[idx], "year": yr.values[idx]}))
    a = pd.concat(rows).dropna(subset=["fwd"])
    a["ex"] = a["fwd"] - a.groupby(["coin", "h"])["fwd"].transform("mean")
    a = a.dropna(subset=["D", "r60"])
    a["prof"] = np.where(a.r60 > 10, "rising", np.where(a.r60 < -10, "falling", "choppy"))
    a["Dbin"] = pd.cut(a.D, [-0.01, 0.5, 2, 5, 10, 20, 1e9],
                       labels=["0-0.5", "0.5-2", "2-5", "5-10", "10-20", ">20"])

    def summ(g):
        n = len(g)
        m = g.ex.mean()
        t = m / (g.ex.std() / np.sqrt(n)) if n > 2 else np.nan
        return pd.Series({"n": n, "mean_ex%": 100 * m, "t": t, "mean_fwd%": 100 * g.fwd.mean()})

    out = {}
    out["h5 prof x Dbin"] = a[a.h == 5].groupby(["prof", "Dbin"], observed=True).apply(summ).round(3)
    near = a[a.D <= 2]
    out["near(D<=2) prof x h"] = near.groupby(["prof", "h"]).apply(summ).round(3)
    nc = a[(a.h == 5) & (a.prof == "choppy") & (a.D <= 2)].copy()
    nc["r30bin"] = pd.cut(nc.r30, [-100, -10, -5, 0, 5, 100])
    out["choppy near h5 by r30"] = nc.groupby("r30bin", observed=True).apply(summ).round(3)
    out["choppy near h5 by year"] = nc.groupby("year").apply(summ).round(3)
    out["choppy near h5 by coin"] = nc.groupby("coin").apply(summ).round(3)
    cs = a[a.prof == "choppy"]
    out["spearman D vs ex, choppy, by h"] = pd.Series(
        {h: stats.spearmanr(cs[cs.h == h].D, cs[cs.h == h].ex).correlation for h in H})
    return out
