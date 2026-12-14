def explore(data):
    import pandas as pd, numpy as np
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].astype(float).values
            allr.append(c[1:] / c[:-1] - 1)
        drift = np.nanmean(np.concatenate(allr))
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float); o = b["open"].astype(float)
            r = c.pct_change()
            vol = r.rolling(30, min_periods=20).std()
            df = pd.DataFrame({
                "coin": coin, "win": w,
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "sig": (2 * (c - (h + l) / 2) / c) / vol,
                "rng": ((h - l) / c) / vol,
                "pos": (c - l) / (h - l),
                "rz": r / vol,
                "r3z": (c / c.shift(3) - 1) / (vol * np.sqrt(3)),
                "body": ((c - o) / c) / vol,
                "uwick": ((h - c) / c) / vol,
                "reg": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated"),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
            })
            for k in [1, 2]:
                df[f"f{k}"] = -(c.shift(-k) / c - 1) + drift * k
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    d = d[d["reg"]].dropna(subset=["sig", "f1", "rz"])
    out = {}

    def stat(x, col="f1"):
        g = x.groupby("day")[col].sum()
        n = len(g)
        t = g.mean() / (g.std(ddof=1) / np.sqrt(n)) if n > 2 else np.nan
        return pd.Series({"n": len(x), "days": n, "mean": x[col].mean(), "t": t, "share>0": (x[col] > 0).mean()})

    for col in ["sig", "rz", "r3z", "body", "rng"]:
        q = pd.qcut(d[col], 5, labels=False, duplicates="drop")
        out[f"regime bars by {col} quintile (0 low, 4 high)"] = d.groupby(q).apply(stat)
    up = d[d["sig"] > 0].copy()
    up["rzq"] = pd.qcut(up["rz"], 3, labels=["small", "mid", "large"])
    up["rnq"] = pd.qcut(up["rng"], 3, labels=["narrow", "mid", "wide"])
    out["upper-half closes: day return tercile x range tercile mean f1"] = up.pivot_table(index="rzq", columns="rnq", values="f1", aggfunc="mean", observed=True)
    out["upper-half closes: counts"] = up.pivot_table(index="rzq", columns="rnq", values="f1", aggfunc="count", observed=True)
    top = d[d["rz"] >= d["rz"].quantile(0.8)]
    out["top day-return quintile by coin"] = top.groupby("coin").apply(stat)
    out["top day-return quintile by window"] = top.groupby("win").apply(stat)
    out["top day-return quintile, 2-day"] = stat(top.dropna(subset=["f2"]), "f2")
    out["corr rz vs f1 (spearman)"] = d[["rz", "f1"]].corr(method="spearman").iloc[0, 1]
    out["corr sig vs f1 (spearman)"] = d[["sig", "f1"]].corr(method="spearman").iloc[0, 1]
    return out
