def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.copy().reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c / c.shift(1) - 1
            vol = r1.rolling(20, min_periods=15).std()
            z = r1 / vol
            r5 = c / c.shift(5) - 1
            z5 = r5 / (vol * np.sqrt(5))
            hi20 = b["high"].astype(float).rolling(20, min_periods=15).max()
            lo20 = b["low"].astype(float).rolling(20, min_periods=15).min()
            pos20 = (c - lo20) / (hi20 - lo20)
            rng = (b["high"] - b["low"]).astype(float)
            cl = (c - b["low"]) / rng.replace(0, np.nan)
            ts = pd.to_datetime(b["timestamp"])
            for h in (1, 2, 3, 5):
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                rows.append(pd.DataFrame({
                    "coin": coin, "win": w, "h": h,
                    "day": ts.iloc[idx].dt.floor("D").values,
                    "z": z.iloc[idx].values, "z5": z5.iloc[idx].values,
                    "pos20": pos20.iloc[idx].values, "cl": cl.iloc[idx].values,
                    "fwd": fwd.iloc[idx].values,
                    "tr": b["regime_trend"].iloc[idx].values,
                    "ag": b["regime_agitation"].iloc[idx].values}))
    D = pd.concat(rows).dropna(subset=["fwd"])
    D["ex"] = D["fwd"] - D.groupby(["coin", "h"])["fwd"].transform("mean")
    D = D[(D.tr != "unknown") & (D.ag != "unknown")]
    D["reg"] = D.tr + " " + D.ag

    def ct(g):
        s = g.groupby("day")["ex"].sum(); n = len(g); nd = len(s)
        m = g["ex"].mean()
        se = s.std(ddof=1) * np.sqrt(nd) / n if nd > 1 else np.nan
        return pd.Series({"n": n, "days": nd, "mean_ex%": 100 * m, "t": m / se if se else np.nan})

    def slope(g, xcol):
        g = g.dropna(subset=[xcol, "ex"])
        if len(g) < 20: return pd.Series({"n": len(g)})
        x = g[xcol].values; y = g["ex"].values
        X = np.c_[np.ones(len(x)), x]
        beta = np.linalg.lstsq(X, y, rcond=None)[0]
        e = y - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        sc = pd.DataFrame(X * e[:, None]).groupby(g["day"].values).sum().values
        V = XtXi @ (sc.T @ sc) @ XtXi
        return pd.Series({"n": len(g), "slope%": 100 * beta[1], "t": beta[1] / np.sqrt(V[1, 1])})

    out = {}
    out["falls z<0 slope on z, by trend x horizon"] = D[D.z < 0].groupby(["tr", "h"]).apply(lambda g: slope(g, "z")).round(3)
    out["rises z>0 slope on z, choppy by agit x horizon"] = D[(D.z > 0) & (D.tr == "choppy")].groupby(["ag", "h"]).apply(lambda g: slope(g, "z")).round(3)
    out["5d scaled return z5 slope, by regime, h=5"] = D[D.h == 5].groupby("reg").apply(lambda g: slope(g, "z5")).round(3)
    out["pos in 20d range slope, by regime, h=5"] = D[D.h == 5].groupby("reg").apply(lambda g: slope(g, "pos20")).round(3)
    ch = D[(D.tr == "choppy") & (D.h == 2) & (D.z < 0)]
    out["choppy falls h2: slope on z by close location third"] = ch.assign(
        clb=pd.cut(ch.cl, [-0.01, 0.33, 0.67, 1.01], labels=["low", "mid", "high"])).groupby("clb", observed=True).apply(lambda g: slope(g, "z")).round(3)

    # book days
    dl = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; d["win"] = w; dl.append(d)
    DD = pd.concat(dl).dropna(subset=["book_return"])
    DD["day"] = pd.to_datetime(DD["day"])
    bd = DD.groupby("day")["book_return"].mean()
    act = bd[bd != 0]
    out["book active days: n, mean bps, share of gain from top 10 days"] = pd.Series({
        "n": len(act), "mean_bps": 1e4 * act.mean(),
        "top10_sum_over_total": act.nlargest(10).sum() / act.sum(),
        "bottom10_sum_over_total": act.nsmallest(10).sum() / act.sum()}).round(3)
    out["book active days by weekday (bps)"] = act.groupby(act.index.weekday).agg(["count", "mean", "std"]).mul([1, 1e4, 1e4]).round(2)
    return out
