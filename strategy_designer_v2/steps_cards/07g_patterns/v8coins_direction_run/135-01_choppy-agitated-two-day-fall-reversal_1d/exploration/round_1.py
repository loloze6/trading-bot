def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            vol = r1.rolling(30, min_periods=20).std()
            r2 = c / c.shift(2) - 1
            z = r2 / (vol * np.sqrt(2))
            r5p = c / c.shift(5) - 1
            z5 = r5p / (vol * np.sqrt(5))
            for h in (5, 10):
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                d = pd.DataFrame({
                    "coin": coin, "w": w, "h": h, "pos": idx,
                    "z": z.values[idx], "z5": z5.values[idx], "fwd": fwd.values[idx],
                    "vol": vol.values[idx],
                    "trend": b["regime_trend"].values[idx], "ag": b["regime_agitation"].values[idx],
                    "wd": pd.to_datetime(b["timestamp"]).dt.weekday.values[idx],
                    "ts": pd.to_datetime(b["timestamp"]).dt.floor("D").values[idx],
                })
                rows.append(d)
    df = pd.concat(rows, ignore_index=True)
    df = df.dropna(subset=["fwd"])
    df["drift"] = df.groupby(["coin", "h"])["fwd"].transform("mean")
    df["ex"] = df["fwd"] - df["drift"]
    df["reg"] = df["trend"].astype(str) + " " + df["ag"].astype(str)

    def summ(g, col="ex"):
        g = g.dropna(subset=[col])
        n = len(g)
        if n < 3:
            return pd.Series({"n": n, "mean": np.nan, "t": np.nan, "days": 0})
        ds = g.groupby("ts")[col].apply(lambda s: (s - g[col].mean()).sum())
        se = np.sqrt((ds ** 2).sum()) / n
        return pd.Series({"n": n, "mean": g[col].mean(), "t": g[col].mean() / se if se > 0 else np.nan,
                          "days": g["ts"].nunique()})

    d10 = df[(df.h == 10) & df.z.notna()].copy()
    d10["zb"] = pd.cut(d10["z"], [-99, -1.5, -0.75, 0, 0.75, 1.5, 99])
    out["h10 by regime x zbin"] = d10.groupby(["reg", "zb"], observed=True).apply(summ).round(4)
    out["h10 by regime all"] = d10.groupby("reg").apply(summ).round(4)

    # signed reversal: slope of ex on z by regime
    sl = []
    for reg, g in d10.groupby("reg"):
        if len(g) > 20:
            r = stats.linregress(g["z"], g["ex"])
            sl.append({"reg": reg, "n": len(g), "slope": r.slope, "t": r.slope / r.stderr})
    out["h10 slope ex on z2"] = pd.DataFrame(sl).round(4)
    sl = []
    for reg, g in d10.dropna(subset=["z5"]).groupby("reg"):
        if len(g) > 20:
            r = stats.linregress(g["z5"], g["ex"])
            sl.append({"reg": reg, "n": len(g), "slope": r.slope, "t": r.slope / r.stderr})
    out["h10 slope ex on z5"] = pd.DataFrame(sl).round(4)

    d5 = df[(df.h == 5) & df.z.notna()].copy()
    sl = []
    for reg, g in d5.groupby("reg"):
        if len(g) > 20:
            r = stats.linregress(g["z"], g["ex"])
            sl.append({"reg": reg, "n": len(g), "slope": r.slope, "t": r.slope / r.stderr})
    out["h5 slope ex on z2"] = pd.DataFrame(sl).round(4)

    # vol level: vol tercile by regime trend
    d10["vq"] = d10.groupby("coin")["vol"].transform(lambda s: pd.qcut(s.rank(method="first"), 3, labels=False))
    out["h10 by trend x vol tercile"] = d10.groupby(["trend", "vq"]).apply(summ).round(4)
    out["h10 by weekday"] = d10.groupby("wd").apply(summ).round(4)

    # book: daily returns, largest gains/losses
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            dd.append(d.assign(coin=coin, w=w))
    D = pd.concat(dd)
    br = D.groupby("day")["book_return"].mean().dropna()
    out["book daily: n, mean bps, sd %"] = f"{len(br)}, {br.mean()*1e4:.2f}, {br.std()*100:.3f}"
    nz = br[br != 0]
    q = nz.abs().quantile(0.95)
    out["book share of sum from top5% abs days"] = round(float(nz[nz.abs() >= q].sum() / nz.sum()), 3) if nz.sum() != 0 else "na"
    return out
