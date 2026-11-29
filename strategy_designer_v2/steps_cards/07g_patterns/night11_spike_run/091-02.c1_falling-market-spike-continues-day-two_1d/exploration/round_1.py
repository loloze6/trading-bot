def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.shift(1).rolling(30, min_periods=20).std()
            z = r / sd
            tr60 = c / c.shift(60) - 1
            tr30 = c / c.shift(30) - 1
            vol30 = r.rolling(30, min_periods=20).std()
            volrank = vol30.rolling(120, min_periods=40).rank(pct=True)
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "ts": pd.to_datetime(b["timestamp"]), "z": z, "tr60": tr60, "tr30": tr30,
                               "volrank": volrank, "r": r})
            for h in [1, 2, 3, 5]:
                df[f"f{h}"] = c.shift(-h) / c - 1
                df[f"g{h}"] = c.shift(-h - 1) / c.shift(-1) - 1  # from end of next day
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    A["day"] = A["ts"].dt.floor("D")
    drift = {h: A.groupby("coin")[f"f{h}"].mean() for h in [1, 2, 3, 5]}
    out = {}
    def tstat(sub, col, h):
        dev = sub[col] - sub["coin"].map(drift[h])
        s = pd.DataFrame({"d": dev, "day": sub["day"]}).dropna().groupby("day")["d"].sum()
        n = len(dev.dropna())
        if len(s) < 5: return (n, np.nan, np.nan)
        return (n, dev.mean(), s.mean() / (s.std(ddof=1) / np.sqrt(len(s))) )
    res = []
    for prof, mask in [("falling60", A.tr60 < -0.10), ("fall30", A.tr30 < -0.10), ("all", A.tr60.notna())]:
        for zb, zm in [("z<-2", A.z < -2), ("-2..-1", (A.z >= -2) & (A.z < -1)), ("-1..0", (A.z >= -1) & (A.z < 0)),
                       ("0..1", (A.z >= 0) & (A.z < 1)), ("1..2", (A.z >= 1) & (A.z < 2)), ("z>=2", A.z >= 2)]:
            for h in [1, 3, 5]:
                sub = A[mask & zm & (A.pos % h == 0)]
                n, m, t = tstat(sub, f"f{h}", h)
                res.append((prof, zb, h, n, round(m * 100, 3) if m == m else m, round(t, 2) if t == t else t))
    out["excess fwd ret % by z bucket"] = pd.DataFrame(res, columns=["prof", "zb", "h", "n", "mean_ex%", "t_day"])
    # slopes of fwd excess on z within falling, up days
    sl = []
    for prof, mask in [("falling60", A.tr60 < -0.10), ("fall30", A.tr30 < -0.10), ("rising60", A.tr60 > 0.10), ("choppy", A.tr60.abs() <= 0.10)]:
        for h in [1, 2, 3, 5]:
            for col in [f"f{h}", f"g{h}"]:
                sub = A[mask & (A.z > 0) & (A.pos % h == 0)][["z", col, "coin"]].dropna()
                y = sub[col] - sub["coin"].map(drift[h])
                if len(sub) > 30:
                    lr = stats.linregress(sub["z"], y)
                    sl.append((prof, h, col[0], len(sub), round(lr.slope * 100, 3), round(lr.slope / lr.stderr, 2)))
    out["slope on z, up days"] = pd.DataFrame(sl, columns=["prof", "h", "from", "n", "slope%", "t"])
    # vol level and weekday in falling
    F = A[(A.tr60 < -0.10)].copy()
    F["vq"] = pd.cut(F.volrank, [0, .33, .66, 1.0], labels=["lowvol", "mid", "high"])
    vv = []
    for v in ["lowvol", "mid", "high"]:
        sub = F[(F.vq == v)]
        n, m, t = tstat(sub, "f1", 1)
        vv.append((v, n, m * 100, t))
    out["falling: next-day excess by vol tercile"] = pd.DataFrame(vv, columns=["vq", "n", "mean%", "t"])
    F["wd"] = F.ts.dt.weekday
    wd = []
    for d in range(7):
        n, m, t = tstat(F[F.wd == d], "f1", 1)
        wd.append((d, n, m * 100, t))
    out["falling: next-day excess by weekday of signal"] = pd.DataFrame(wd, columns=["wd", "n", "mean%", "t"])
    n, m, t = tstat(A[A.tr60.notna()], "f1", 1)
    out["usual 1d drift ex check"] = f"n={n}"
    out["count bars falling60"] = int((A.tr60 < -0.10).sum())
    out["count bars all with tr60"] = int(A.tr60.notna().sum())
    return out
