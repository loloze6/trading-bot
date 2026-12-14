def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    out = {}
    H = [1, 3, 5, 10, 15]
    drift = {}
    rows = []
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]; hi = df["high"]; lo = df["low"]; op = df["open"]
            rr = ((hi - lo) / c).rolling(30, min_periods=30).mean()
            r3 = c / c.shift(3) - 1
            sc = r3 / rr
            z = (sc - sc.rolling(60, min_periods=20).mean()) / sc.rolling(60, min_periods=20).std()
            r20 = c / c.shift(20) - 1
            r60 = c / c.shift(60) - 1
            vrel = df["volume"].rolling(3).mean() / df["volume"].rolling(30, min_periods=10).mean()
            clv = (c - lo) / (hi - lo).replace(0, np.nan)
            hi20 = hi.rolling(20, min_periods=20).max()
            dist_hi = c / hi20 - 1
            wick = (hi - c) / (hi - lo).replace(0, np.nan)
            n = len(df)
            for h in H:
                for i in range(0, n - h, h):
                    if df["regime_trend"].iloc[i] != "falling" or df["regime_agitation"].iloc[i] != "agitated":
                        continue
                    rows.append(dict(coin=coin, h=h, day=str(df["timestamp"].iloc[i])[:10],
                        sc=sc.iloc[i], z=z.iloc[i], r20=r20.iloc[i], r60=r60.iloc[i], vrel=vrel.iloc[i],
                        clv=clv.iloc[i], dist_hi=dist_hi.iloc[i], wick=wick.iloc[i],
                        r1=c.iloc[i] / c.iloc[i-1] - 1 if i > 0 else np.nan,
                        unus=c.iloc[i + h] / c.iloc[i] - 1 - drift[(coin, h)]))
    d = pd.DataFrame(rows).dropna(subset=["sc"])
    def tday(g):
        g = g.dropna(subset=["unus"])
        s = g.groupby("day")["unus"].sum()
        m = g["unus"].mean()
        se = s.std(ddof=1) * np.sqrt(len(s)) / len(g) if len(s) > 1 else np.nan
        return pd.Series(dict(n=len(g), days=len(s), short_unus=-m, t_short=-m / se if se else np.nan))
    r = d[d.sc > 0].copy()
    out["rise_all_by_h"] = r.groupby("h").apply(tday)
    zr = d[d.z > 0].copy()
    zr["zq"] = zr.groupby("h")["z"].transform(lambda s: pd.qcut(s, 3, labels=False, duplicates="drop"))
    out["z_pos_tercile"] = zr.groupby(["h", "zq"]).apply(tday)
    for col in ["r20", "r60", "vrel", "clv", "dist_hi", "wick", "r1"]:
        x = r.dropna(subset=[col]).copy()
        x["b"] = x.groupby("h")[col].transform(lambda s: pd.qcut(s, 2, labels=False, duplicates="drop"))
        out["rise_by_" + col + "_half"] = x[x.h.isin([3, 5, 10])].groupby(["h", "b"]).apply(tday)
    return out
