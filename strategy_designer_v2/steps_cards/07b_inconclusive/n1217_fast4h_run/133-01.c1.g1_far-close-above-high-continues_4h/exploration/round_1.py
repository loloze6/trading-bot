def explore(data):
    import numpy as np, pandas as pd
    H = [1, 3, 6, 12]
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; hi = b["high"].values; lo = b["low"].values; v = b["volume"].values
            ph = pd.Series(hi).shift(1).rolling(6).max().values
            pl = pd.Series(lo).shift(1).rolling(6).min().values
            rng = pd.Series(hi - lo).shift(1).rolling(30).mean().values
            vr = v / pd.Series(v).shift(1).rolling(30).mean().values
            ts = pd.to_datetime(b["timestamp"])
            n = len(b)
            for h in H:
                for i in range(0, n - h, h):
                    rows.append((coin, w, h, i, c[i + h] / c[i] - 1, (c[i] - ph[i]) / rng[i], (hi[i] - ph[i]) / rng[i],
                                 (pl[i] - c[i]) / rng[i], (pl[i] - lo[i]) / rng[i], vr[i],
                                 b["regime_trend"].iloc[i], b["regime_agitation"].iloc[i], ts.iloc[i].floor("D"), ts.iloc[i].year))
    df = pd.DataFrame(rows, columns=["coin", "w", "h", "i", "ret", "cabove", "habove", "cbelow", "lbelow", "vr", "trend", "agit", "day", "year"])
    df["drift"] = df.groupby(["coin", "h"])["ret"].transform("mean")
    df["um"] = df["ret"] - df["drift"]
    df = df.dropna(subset=["cabove", "cbelow"])

    def stat(g, sign=1):
        x = sign * g["um"]
        m = x.mean()
        d = (x - m).groupby(g["day"]).sum()
        se = np.sqrt((d ** 2).sum()) / len(x) if len(x) > 1 else np.nan
        return pd.Series({"n": len(x), "days": g["day"].nunique(), "mean_um_%": 100 * m, "t": m / se if se else np.nan})

    out = {}
    brk = df[df.cabove > 0]
    out["breakout long by horizon"] = brk.groupby("h").apply(stat)
    out["sweep-reclaim above (short) by h"] = df[(df.habove > 0) & (df.cabove <= 0)].groupby("h").apply(lambda g: stat(g, -1))
    out["sweep-reclaim below (long) by h"] = df[(df.lbelow > 0) & (df.cbelow <= 0)].groupby("h").apply(stat)
    out["breakdown below, short, by h"] = df[df.cbelow > 0].groupby("h").apply(lambda g: stat(g, -1))
    b3 = brk[brk.h == 3].copy()
    b3["q"] = pd.qcut(b3.cabove, 5, labels=False)
    out["breakout 12h by depth quintile"] = b3.groupby("q").apply(stat)
    out["breakout 12h by coin"] = b3.groupby("coin").apply(stat)
    out["breakout 12h by trend"] = b3.groupby("trend").apply(stat)
    out["breakout 12h by agitation"] = b3.groupby("agit").apply(stat)
    out["breakout 12h by year"] = b3.groupby("year").apply(stat)
    b3["vq"] = pd.qcut(b3.vr, 3, labels=False)
    out["breakout 12h by volume tercile"] = b3.groupby("vq").apply(stat)
    b12 = brk[brk.h == 12].copy()
    out["breakout 48h by trend"] = b12.groupby("trend").apply(stat)
    return out
