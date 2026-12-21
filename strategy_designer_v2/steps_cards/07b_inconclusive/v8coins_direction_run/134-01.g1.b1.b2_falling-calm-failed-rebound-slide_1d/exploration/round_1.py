def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [5, 10, 20]
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        g = {h: [] for h in H}
        for w, b in wins.items():
            c = b["close"].values
            for h in H:
                idx = np.arange(0, len(c) - h, h)
                g[h] += list(c[idx + h] / c[idx] - 1)
        drift[coin] = {h: (np.mean(g[h]) if g[h] else np.nan) for h in H}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r = c.pct_change()
            sd = r.rolling(20).std()
            z1 = r / sd
            n = len(b)
            for t in range(2, n):
                zf = z1.iloc[t - 2]
                if not np.isfinite(zf) or zf > -2:
                    continue
                rec = (c.iloc[t] / c.iloc[t - 2] - 1) / sd.iloc[t]
                d = {"coin": coin, "win": w, "t": t, "day": str(b["timestamp"].iloc[t])[:10],
                     "year": str(b["timestamp"].iloc[t])[:4], "zf": zf, "rec": rec,
                     "trend": b["regime_trend"].iloc[t], "agit": b["regime_agitation"].iloc[t]}
                for h in H:
                    d[f"u{h}"] = (-(c.iloc[t + h] / c.iloc[t] - 1 - drift[coin][h])) if t + h < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    # dedupe: one per 20-bar grid cell per coin-window
    df["cell"] = df["t"] // 20
    df = df.sort_values(["coin", "win", "t"]).drop_duplicates(["coin", "win", "cell"])
    df["reg"] = df["trend"] + " " + df["agit"]
    df["slide"] = np.where(df["rec"] < 0, "slide", "rebound")

    def summ(x, col):
        x = x.dropna(subset=[col])
        if len(x) < 3:
            return pd.Series({"n": len(x)})
        dsum = x.groupby("day")[col].sum()
        m = x[col].mean()
        G = len(dsum)
        dev = x.groupby("day")[col].apply(lambda s: (s - m).sum())
        se = np.sqrt((dev ** 2).sum() * G / (G - 1)) / len(x) if G > 1 else np.nan
        return pd.Series({"n": len(x), "days": G, "mean": m, "t": m / se if se else np.nan,
                          "spear_rec": stats.spearmanr(-x["rec"], x[col]).correlation})
    out = {}
    fc = df[df["reg"] == "falling calm"]
    out["falling calm by slide/rebound, h"] = pd.concat(
        {f"{s} u{h}": summ(fc[fc.slide == s], f"u{h}") for s in ["slide", "rebound"] for h in H}, axis=1).T
    out["by regime, slide only, u20"] = fc.pipe(lambda _: pd.DataFrame(
        {r: summ(df[(df.reg == r) & (df.slide == "slide")], "u20") for r in df.reg.unique()}).T)
    out["calm any trend slide u20/u10"] = pd.DataFrame(
        {f"u{h}": summ(df[(df.agit == "calm") & (df.slide == "slide")], f"u{h}") for h in H}).T
    fs = fc[fc.slide == "slide"]
    out["falling calm slide by coin u20"] = fs.groupby("coin").apply(lambda x: summ(x, "u20"))
    out["falling calm slide by year u20"] = fs.groupby("year").apply(lambda x: summ(x, "u20"))
    fc2 = fc.dropna(subset=["u20"]).copy()
    fc2["recq"] = pd.qcut(fc2["rec"], 4, labels=False, duplicates="drop")
    out["falling calm by recovery quartile u20"] = fc2.groupby("recq").agg(n=("u20", "size"), rec=("rec", "mean"), u20=("u20", "mean"), u10=("u10", "mean"))
    return out
