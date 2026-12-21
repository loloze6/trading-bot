def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            tc = b["trade_count"].astype(float)
            vol = b["volume"].astype(float)
            size = vol * c / tc.replace(0, np.nan)
            r1 = c.pct_change()
            sd = r1.rolling(30, min_periods=20).std().shift(1)
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "z": r1 / sd,
                "cnt": np.log(tc / tc.rolling(30, min_periods=20).mean().shift(1)),
                "size": np.log(size / size.rolling(30, min_periods=20).mean().shift(1)),
                "vr": np.log(vol / vol.rolling(30, min_periods=20).mean().shift(1)),
                "f2": c.shift(-2) / c - 1, "f4": c.shift(-4) / c - 1,
                "agit": b["regime_agitation"].astype(str), "trend": b["regime_trend"].astype(str),
                "alloc": b["postRebalance_current_allocation"],
                "year": pd.to_datetime(b["timestamp"]).dt.year,
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    for h in (2, 4):
        m = d[d.pos % h == 0].groupby("coin")[f"f{h}"].mean()
        d[f"u{h}"] = d[f"f{h}"] - d["coin"].map(m)
    def summ(x, col="u2"):
        x = x.dropna(subset=[col])
        n = len(x)
        if n < 3:
            return pd.Series({"n": n, "mean%": np.nan, "t_day": np.nan, "days": 0})
        s = x.groupby("day")[col].sum()
        # day-clustered t: mean of cases, se from day sums
        mu = x[col].mean()
        dev = (x[col] - mu).groupby(x["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / n
        return pd.Series({"n": n, "mean%": 100 * mu, "t_day": mu / se, "days": len(s)})
    out = {}
    g = d[d.pos % 2 == 0].dropna(subset=["u2", "z", "cnt", "size", "vr"]).copy()
    falls = g[g.z < 0].copy()
    falls["cq"] = pd.qcut(falls.cnt, 4, labels=False)
    falls["vq"] = pd.qcut(falls.vr, 4, labels=False)
    falls["zq"] = pd.qcut(falls.z, 3, labels=False)
    out["falls by count quartile"] = falls.groupby("cq").apply(summ)
    out["falls by volume quartile"] = falls.groupby("vq").apply(summ)
    out["falls: count q x agit"] = falls.groupby(["agit", "cq"]).apply(summ)
    out["falls: count q x trend"] = falls.groupby(["trend", "cq"]).apply(summ)
    out["falls: depth tercile x count q mean%"] = falls.pivot_table(index="zq", columns="cq", values="u2", aggfunc="mean") * 100
    falls["szneg"] = falls["size"] < 0
    out["falls top count half: size<0 vs not"] = falls[falls.cnt > falls.cnt.median()].groupby("szneg").apply(summ)
    falls["prod"] = -falls.z * falls.cnt.clip(lower=0)
    out["falls: spearman u2"] = pd.Series({
        "cnt": stats.spearmanr(falls.cnt, falls.u2)[0], "vr": stats.spearmanr(falls.vr, falls.u2)[0],
        "size": stats.spearmanr(falls["size"], falls.u2)[0], "-z*cnt+": stats.spearmanr(falls["prod"], falls.u2)[0],
        "-z": stats.spearmanr(-falls.z, falls.u2)[0]})
    falls["pq"] = pd.qcut(falls["prod"].rank(method="first"), 4, labels=False)
    out["falls by -z*cnt+ quartile"] = falls.groupby("pq").apply(summ)
    out["falls by -z*cnt+ quartile, by year"] = falls.groupby(["year", "pq"]).apply(summ)["mean%"].unstack()
    rises = g[g.z > 0].copy()
    rises["cq"] = pd.qcut(rises.cnt, 4, labels=False)
    out["rises by count quartile (u2)"] = rises.groupby("cq").apply(summ)
    g4 = d[d.pos % 4 == 0].dropna(subset=["u4", "z", "cnt"]).copy()
    f4 = g4[g4.z < 0].copy()
    f4["cq"] = pd.qcut(f4.cnt, 4, labels=False)
    out["falls 4d by count quartile"] = f4.groupby("cq").apply(lambda x: summ(x, "u4"))
    out["falls by coin, top count quartile"] = falls[falls.cq == 3].groupby("coin").apply(summ)
    return out
