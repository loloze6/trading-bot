def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            v = b["volume"].astype(float)
            ts = pd.to_datetime(b["timestamp"], utc=True)
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "hour": ts.dt.hour.values, "day": ts.dt.floor("D").astype("int64").values,
                               "trend": b["regime_trend"].values, "agit": b["regime_agitation"].values})
            r4 = c / c.shift(4) - 1
            r24 = c / c.shift(24) - 1
            df["z4"] = (r4 / r4.abs().rolling(720, min_periods=200).mean()).values
            df["z24"] = (r24 / r24.abs().rolling(720, min_periods=200).mean()).values
            hr = c.pct_change()
            df["vr"] = (hr.rolling(24).std() / hr.rolling(720, min_periods=200).std()).values
            vh = pd.Series(v.values)
            # relative volume of last 4 hours vs mean of the 30 days before (habitual by clock: same-hour mean)
            v4 = vh.rolling(4).sum()
            sameh = sum(v4.shift(24 * k) for k in range(1, 31)) / 30
            allm = vh.rolling(720, min_periods=200).mean().shift(1) * 4
            df["quiet"] = (sameh / allm).values
            for h in (8, 24, 72):
                df[f"f{h}"] = (c.shift(-h) / c - 1).values
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    for h in (8, 24, 72):
        g = D[D.pos % h == 0]
        drift = g.groupby("coin")[f"f{h}"].mean()
        D[f"e{h}"] = D[f"f{h}"] - D["coin"].map(drift)

    def dayt(g, val):
        x = g.dropna(subset=[val])
        if len(x) < 30: return pd.Series({"n": len(x), "days": 0, "mean%": np.nan, "t_day": np.nan})
        m = x[val].mean()
        s = (x[val] - m).groupby(x["day"]).sum()
        se = np.sqrt((s ** 2).sum()) / len(x)
        return pd.Series({"n": len(x), "days": x["day"].nunique(), "mean%": 100 * m, "t_day": m / se})

    out = {}
    D["hc"] = (D["hour"] + 1) % 24  # hour of the close
    # habitual quietness by close hour
    out["mean habitual vol of 4h ending at close hour (1=day avg)"] = D.groupby("hc")["quiet"].mean().round(3)
    for h in (8, 24):
        g = D.dropna(subset=["z4", f"e{h}"]).copy()
        g = g[g.z4.abs() > 1]
        g["rev"] = -np.sign(g.z4) * g[f"e{h}"]
        out[f"rev{h} after |z4|>1 by close hour, day-clustered"] = g.groupby("hc").apply(lambda x: dayt(x, "rev"))
    # graded: close hours 0-3 UTC, reversal over 8h by |z4| bin
    g = D[D.hc.isin([0, 1, 2, 3])].dropna(subset=["z4", "e8"]).copy()
    g["rev"] = -np.sign(g.z4) * g["e8"]
    g["bin"] = pd.cut(g.z4.abs(), [0, 0.5, 1, 2, 3, 100])
    out["rev8, close hour 0-3, by |z4|"] = g.groupby("bin").apply(lambda x: dayt(x, "rev"))
    # by window group for 0-3 close hours |z4|>1
    g2 = g[g.z4.abs() > 1]
    out["rev8, close 0-3 |z4|>1 by window"] = g2.groupby("win").apply(lambda x: dayt(x, "rev"))
    out["rev8, close 0-3 |z4|>1 by regime"] = g2.groupby(["trend", "agit"]).apply(lambda x: dayt(x, "rev"))
    # vol-ratio continuation, day clustered
    for h in (24, 72):
        g = D[D.pos % h == 0].dropna(subset=["z24", "vr", f"e{h}"]).copy()
        g["cont"] = np.sign(g.z24) * g[f"e{h}"]
        g["vrq"] = pd.qcut(g.vr, 5, labels=False)
        out[f"cont{h} after 24h move by vol ratio quintile"] = g.groupby("vrq").apply(lambda x: dayt(x, "cont"))
        lo = g[g.vrq == 0].copy()
        lo["bin"] = pd.cut(lo.z24.abs(), [0, 0.5, 1, 2, 100])
        out[f"cont{h}, lowest vr quintile, by |z24|"] = lo.groupby("bin").apply(lambda x: dayt(x, "cont"))
        if h == 24:
            out["cont24 lowest vr by regime"] = lo.groupby(["trend", "agit"]).apply(lambda x: dayt(x, "cont"))
            out["cont24 lowest vr by window"] = lo.groupby("win").apply(lambda x: dayt(x, "cont"))
    return out
