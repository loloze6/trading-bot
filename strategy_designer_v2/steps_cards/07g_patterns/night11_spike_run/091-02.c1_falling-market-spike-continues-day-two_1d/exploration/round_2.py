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
            v30 = r.rolling(30, min_periods=20).std()
            vrank = v30.rolling(365, min_periods=120).apply(lambda x: (x <= x[-1]).mean(), raw=True)
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "ts": pd.to_datetime(b["timestamp"]), "z": z, "tr60": tr60, "vr": vrank})
            for h in [1, 2, 3]:
                df[f"f{h}"] = c.shift(-h) / c - 1
                df[f"g{h}"] = c.shift(-h - 1) / c.shift(-1) - 1
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    A["day"] = A.ts.dt.floor("D"); A["year"] = A.ts.dt.year
    drift = {h: A.groupby("coin")[f"f{h}"].mean() for h in [1, 2, 3]}
    A["prof"] = np.where(A.tr60 < -0.1, "falling", np.where(A.tr60 > 0.1, "rising", np.where(A.tr60.notna(), "choppy", None)))
    A["agit"] = np.where(A.vr > 0.5, "agit", np.where(A.vr.notna(), "calm", None))
    def dayslope(sub, col, h):
        sub = sub[["z", col, "coin", "day"]].dropna()
        if len(sub) < 30: return (len(sub), np.nan, np.nan, np.nan)
        y = sub[col] - sub["coin"].map(drift[h])
        x = sub["z"] - sub["z"].mean()
        b = (x * y).sum() / (x * x).sum()
        e = y - y.mean() - b * x
        s = (x * e).groupby(sub["day"]).sum()
        se = np.sqrt((s ** 2).sum()) / (x * x).sum()
        return (len(sub), sub.day.nunique(), round(b * 100, 3), round(b / se, 2))
    out = {}
    res = []
    for p in ["falling", "rising", "choppy"]:
        for ag in ["all", "calm", "agit"]:
            m = (A.prof == p) & (A.z > 0)
            if ag != "all": m &= (A.agit == ag)
            for h, col in [(1, "g1"), (2, "f2"), (2, "g2"), (3, "f3")]:
                n, nd, b, t = dayslope(A[m & (A.pos % h == 0)], col, h)
                res.append((p, ag, h, col[0], n, nd, b, t))
    out["day-clustered slope, up days"] = pd.DataFrame(res, columns=["prof", "ag", "h", "from", "n", "days", "slope%", "t"])
    # robustness: falling g1 and choppy f2, rising f3 by year
    rb = []
    for p, h, col in [("falling", 1, "g1"), ("choppy", 2, "f2"), ("rising", 3, "f3")]:
        for y in sorted(A.year.unique()):
            m = (A.prof == p) & (A.z > 0) & (A.year == y) & (A.pos % h == 0)
            n, nd, b, t = dayslope(A[m], col, h)
            rb.append((p, col, y, n, b, t))
    out["by year"] = pd.DataFrame(rb, columns=["prof", "col", "year", "n", "slope%", "t"])
    # by coin
    rc = []
    for p, h, col in [("falling", 1, "g1"), ("choppy", 2, "f2"), ("rising", 3, "f3")]:
        for cn in sorted(A.coin.unique()):
            m = (A.prof == p) & (A.z > 0) & (A.coin == cn) & (A.pos % h == 0)
            n, nd, b, t = dayslope(A[m], col, h)
            rc.append((p, col, cn, n, b, t))
    out["by coin"] = pd.DataFrame(rc, columns=["prof", "col", "coin", "n", "slope%", "t"])
    # falling: excess day-two return by z bucket (up days), and top quintile
    F = A[(A.prof == "falling") & (A.z > 0)].dropna(subset=["g1"])
    F["q"] = pd.qcut(F.z, 5, labels=False)
    F["ex"] = F.g1 - F.coin.map(drift[1])
    out["falling up days: day-two excess by z quintile"] = F.groupby("q").agg(n=("ex", "size"), zmean=("z", "mean"), ex_pct=("ex", lambda s: s.mean() * 100))
    C = A[(A.prof == "choppy") & (A.z > 0) & (A.pos % 2 == 0)].dropna(subset=["f2"])
    C["q"] = pd.qcut(C.z, 5, labels=False)
    C["ex"] = C.f2 - C.coin.map(drift[2])
    out["choppy up days: 2d excess by z quintile"] = C.groupby("q").agg(n=("ex", "size"), zmean=("z", "mean"), ex_pct=("ex", lambda s: s.mean() * 100), med=("ex", lambda s: s.median() * 100))
    return out
