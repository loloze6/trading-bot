def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            if len(b) < 30:
                continue
            fr = b["funding_rate"].astype(float)
            m = fr.rolling(60, min_periods=20).mean()
            s = fr.rolling(60, min_periods=20).std()
            z = (fr - m) / s
            c = b["close"].astype(float).values
            ret20 = pd.Series(c).pct_change(20)
            day = pd.to_datetime(b["timestamp"]).dt.floor("D")
            for h in (1, 2, 3, 5, 10):
                for i in range(0, len(b) - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, day=day.iloc[i],
                                     z=z.iloc[i], fr=fr.iloc[i], r20=ret20.iloc[i],
                                     ret=c[i + h] / c[i] - 1,
                                     trend=b["regime_trend"].iloc[i],
                                     agit=b["regime_agitation"].iloc[i]))
    df = pd.DataFrame(rows).dropna(subset=["z", "ret"])
    df["ex"] = df["ret"] - df.groupby(["coin", "h"])["ret"].transform("mean")
    df["zp"] = df["z"].clip(lower=0)
    df["zn"] = (-df["z"]).clip(lower=0)

    def clt(x, y, d):
        x = np.asarray(x, float); y = np.asarray(y, float)
        ok = ~(np.isnan(x) | np.isnan(y)); x, y, d = x[ok], y[ok], np.asarray(d)[ok]
        xc = x - x.mean()
        if len(x) < 10 or (xc ** 2).sum() == 0:
            return np.nan, np.nan, len(x)
        b = (xc * (y - y.mean())).sum() / (xc ** 2).sum()
        e = y - y.mean() - b * xc
        g = pd.Series(xc * e).groupby(d).sum()
        G = len(g)
        var = (g ** 2).sum() / (xc ** 2).sum() ** 2 * G / max(G - 1, 1)
        return b, b / np.sqrt(var), len(x)

    def dayt(v, d):
        s = pd.Series(np.asarray(v)).groupby(np.asarray(d)).sum()
        n = len(v)
        return np.mean(v), np.mean(v) / (s.std(ddof=1) * np.sqrt(len(s)) / n), n, len(s)

    out = {}
    r = []
    for h, g in df.groupby("h"):
        bp, tp, n = clt(g["zp"], g["ex"], g["day"])
        bn, tn, _ = clt(g["zn"], g["ex"], g["day"])
        a = g[g.z > 1]; mean, t, nc, nd = dayt(a["ex"].values, a["day"].values)
        bl = g[g.z < -1]; mean2, t2, nc2, nd2 = dayt(bl["ex"].values, bl["day"].values)
        r.append(dict(h=h, slope_above=bp, t_above=tp, slope_below=bn, t_below=tn, n=n,
                      ex_z_gt1=mean, t_gt1=t, n_gt1=nc, days_gt1=nd,
                      ex_z_lt1=mean2, t_lt1=t2, n_lt1=nc2))
    out["above-side and below-side slopes by horizon"] = pd.DataFrame(r)
    r = []
    for (h, tr), g in df[df.h.isin([1, 3, 5])].groupby(["h", "trend"]):
        bp, tp, n = clt(g["zp"], g["ex"], g["day"])
        bn, tn, _ = clt(g["zn"], g["ex"], g["day"])
        r.append(dict(h=h, trend=tr, slope_above=bp, t_above=tp, slope_below=bn, t_below=tn, n=n))
    out["sides by trend"] = pd.DataFrame(r)
    r = []
    for (h, c), g in df[df.h.isin([1, 3])].groupby(["h", "coin"]):
        bp, tp, n = clt(g["zp"], g["ex"], g["day"])
        r.append(dict(h=h, coin=c, slope_above=bp, t_above=tp, n=n))
    out["above side by coin h1 h3"] = pd.DataFrame(r)
    r = []
    for (h, w), g in df[df.h.isin([1, 3])].groupby(["h", "w"]):
        bp, tp, n = clt(g["zp"], g["ex"], g["day"])
        r.append(dict(h=h, w=w, slope_above=bp, t_above=tp, n=n))
    out["above side by window h1 h3"] = pd.DataFrame(r)
    g = df[df.h == 3]
    out["corr z with past 20d return (h3 grid)"] = float(g[["z", "r20"]].dropna().corr().iloc[0, 1])
    bp, tp, n = clt(g["r20"], g["ex"], g["day"])
    out["h3 slope on past 20d return alone"] = f"slope {bp:.4f} t {tp:.2f} n {n}"
    # z above controlling for r20: residualise z on r20
    gg = g.dropna(subset=["r20"]).copy()
    bz = np.polyfit(gg["r20"], gg["zp"], 1)
    gg["zres"] = gg["zp"] - np.polyval(bz, gg["r20"])
    bp, tp, n = clt(gg["zres"], gg["ex"], gg["day"])
    out["h3 above-side z net of past 20d return"] = f"slope {bp:.4f} t {tp:.2f} n {n}"
    return out
