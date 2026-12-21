def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            d = df.reset_index(drop=True).copy()
            c = d["close"].astype(float); h = d["high"].astype(float); v = d["volume"].astype(float)
            o = d["open"].astype(float); l = d["low"].astype(float)
            d["vr"] = v / v.shift(1).rolling(30).mean()
            d["lvr"] = np.log(d["vr"])
            d["brk"] = c / h.shift(1).rolling(6).max() - 1
            d["r1"] = c.pct_change()
            d["vol30"] = d["r1"].rolling(30).std()
            d["z1"] = d["r1"] / d["vol30"].shift(1)
            d["pos"] = (c - l) / (h - l).replace(0, np.nan)
            for H in (1, 2, 3, 6, 12):
                d[f"f{H}"] = c.shift(-H) / c - 1
                d[f"g{H}"] = (np.arange(len(d)) % H) == 0
            d["coin"] = coin; d["win"] = w
            ts = pd.to_datetime(d["timestamp"])
            d["day"] = ts.dt.floor("D"); d["year"] = ts.dt.year
            rows.append(d[["coin","win","day","year","vr","lvr","brk","r1","z1","pos","vol30",
                           "f1","f2","f3","f6","f12","g1","g2","g3","g6","g12","regime_trend","regime_agitation"]])
    A = pd.concat(rows, ignore_index=True)
    for H in (1, 2, 3, 6, 12):
        drift = A[A[f"g{H}"]].groupby("coin")[f"f{H}"].mean()
        A[f"x{H}"] = A[f"f{H}"] - A["coin"].map(drift)
        sd = A[A[f"g{H}"]].groupby("coin")[f"f{H}"].std()
        A[f"s{H}"] = A[f"x{H}"] / A["coin"].map(sd)

    def stat(sub, H, grid=True):
        s = sub[sub[f"g{H}"]] if grid else sub
        s = s.dropna(subset=[f"x{H}"])
        n = len(s)
        if n < 30: return pd.Series({"n": n, "mean%": np.nan, "t": np.nan})
        S = s.groupby("day")[f"x{H}"].sum(); G = len(S)
        se = np.sqrt(G/(G-1)*(S**2).sum())/n
        return pd.Series({"n": n, "days": G, "mean%": 100*s[f"x{H}"].mean(), "t": s[f"x{H}"].mean()/se,
                          "strength": s[f"s{H}"].mean()})
    def slope(sub, H, xcol):
        s = sub[sub[f"g{H}"]].dropna(subset=[f"x{H}", xcol])
        x = s[xcol] - s[xcol].mean(); y = s[f"x{H}"]
        b = (x*y).sum()/(x*x).sum()
        e = (y - y.mean() - b*x)
        S = (x*e).groupby(s["day"]).sum(); G = len(S)
        se = np.sqrt(G/(G-1)*(S**2).sum())/(x*x).sum()
        return pd.Series({"n": len(s), "days": G, "slope%": 100*b, "t": b/se})
    out = {}
    B = A[A["brk"] > 0].copy()
    out["breakout: slope of fwd move on log vol ratio, by horizon"] = pd.DataFrame({H: slope(B, H, "lvr") for H in (1,2,3,6,12)}).T
    B["vrq"] = pd.qcut(B["vr"], 5, labels=False)
    out["breakout vol quintile h2"] = B.groupby("vrq").apply(lambda s: stat(s, 2))
    B["heavy"] = B["vr"] > 1
    B["half"] = np.where(B["year"] <= 2020, "<=2020", ">2020")
    out["breakout heavy/light x period h3"] = B.groupby(["half","heavy"]).apply(lambda s: stat(s, 3))
    out["breakout slope lvr h3 by period"] = B.groupby("half").apply(lambda s: slope(s, 3, "lvr"))
    out["breakout slope lvr h3 by coin"] = B.groupby("coin").apply(lambda s: slope(s, 3, "lvr"))
    out["breakout slope lvr h3 by trend"] = B.groupby("regime_trend").apply(lambda s: slope(s, 3, "lvr"))
    out["breakout slope lvr h3 by agitation"] = B.groupby("regime_agitation").apply(lambda s: slope(s, 3, "lvr"))
    U = A[A["r1"] > 0].copy()
    out["up bars (any): slope on lvr by horizon"] = pd.DataFrame({H: slope(U, H, "lvr") for H in (1,2,3,6,12)}).T
    Un = U[U["brk"] <= 0]
    out["up bars NOT breakouts: slope lvr by horizon"] = pd.DataFrame({H: slope(Un, H, "lvr") for H in (1,3,6)}).T
    U["half"] = np.where(U["year"] <= 2020, "<=2020", ">2020")
    out["up bars slope lvr h6 by period"] = U.groupby("half").apply(lambda s: slope(s, 6, "lvr"))
    D = A[A["r1"] < 0]
    out["down bars: slope lvr by horizon"] = pd.DataFrame({H: slope(D, H, "lvr") for H in (1,3,6)}).T
    return out
