def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float)
            n = len(b)
            r1 = c.pct_change()
            d = {"coin": coin, "w": w, "i": np.arange(n), "r1": r1,
                 "clv": (c - l) / (h - l),
                 "ca": ((b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")).values,
                 "ts": pd.to_datetime(b["timestamp"]).dt.floor("D")}
            for L in (5, 10, 20, 30):
                hh = h.rolling(L).max(); ll = l.rolling(L).min()
                d["pos%d" % L] = (c - ll) / (hh - ll)
            for hz in (1, 2, 3, 5):
                d["f%d" % hz] = c.shift(-hz) / c - 1
            rows.append(pd.DataFrame(d))
    A = pd.concat(rows, ignore_index=True)
    out = {}
    # per coin drift and sd per horizon on its own grid
    res = []
    for hz in (1, 2, 3, 5):
        g = A[(A.i % hz == 0) & A["f%d" % hz].notna()]
        m = g.groupby("coin")["f%d" % hz].mean(); s = g.groupby("coin")["f%d" % hz].std()
        A["x%d" % hz] = A["f%d" % hz] - A.coin.map(m)
        A["z%d" % hz] = A["x%d" % hz] / A.coin.map(s)
    def slope_t(df, xcol, ycol):
        df = df[[xcol, ycol, "ts"]].dropna()
        if len(df) < 15: return (len(df), np.nan, np.nan, np.nan)
        x = -df[xcol].values; y = df[ycol].values  # negated: lower position -> larger
        r = stats.linregress(x, y)
        return (len(df), r.slope, r.slope / r.stderr, y.mean())
    # horizon x range length, down days in ca, every offset pooled per offset
    for hz in (1, 2, 3, 5):
        for L in (5, 10, 20, 30):
            for off in range(hz):
                H = A[(A.i % hz == off) & A.ca & (A.r1 < 0)]
                n, sl, t, my = slope_t(H, "pos%d" % L, "z%d" % hz)
                res.append({"hz": hz, "L": L, "off": off, "n": n, "slope_z": sl, "t": t, "mean_z": my})
    R = pd.DataFrame(res)
    out["down_slope_by_hz_L"] = R.groupby(["hz", "L"]).agg(n=("n", "mean"), slope_z=("slope_z", "mean"),
                                                           t_mean=("t", "mean"), t_min=("t", "min"), mean_z=("mean_z", "mean")).round(3)
    # same for up days and all days, L=10, hz=1 and 3
    res2 = []
    for hz in (1, 3):
        for lab, cond in (("up", A.r1 > 0), ("all", A.r1.notna())):
            for off in range(hz):
                H = A[(A.i % hz == off) & A.ca & cond]
                n, sl, t, my = slope_t(H, "pos10", "z%d" % hz)
                res2.append({"hz": hz, "days": lab, "off": off, "n": n, "slope_z": sl, "t": t})
    out["up_all_slope_L10"] = pd.DataFrame(res2).round(3)
    # clv slope (close in day's range) in ca, down days, hz 1 and 3
    res3 = []
    for hz in (1, 3):
        for off in range(hz):
            H = A[(A.i % hz == off) & A.ca & (A.r1 < 0)]
            n, sl, t, my = slope_t(H, "clv", "z%d" % hz)
            res3.append({"hz": hz, "off": off, "n": n, "slope_z": sl, "t": t})
    out["down_clv_slope"] = pd.DataFrame(res3).round(3)
    # 1-day: down days by pos10 quintile, z1 mean, by year
    H = A[A.ca & (A.r1 < 0) & A.z1.notna() & A.pos10.notna()].copy()
    H["q"] = pd.cut(H.pos10, [-.01, .2, .4, .6, .8, 1.01])
    r = H.groupby("q").agg(n=("x1", "size"), mean_x1=("x1", "mean"), sd=("x1", "std"))
    r["t"] = r.mean_x1 / (r.sd / np.sqrt(r.n))
    out["down_1d_by_pos10"] = r.round(4)
    H["year"] = H.ts.dt.year
    yy = []
    for y, s in H.groupby("year"):
        n, sl, t, my = slope_t(s, "pos10", "z1"); yy.append({"year": y, "n": n, "slope_z": sl, "t": t})
    out["down_1d_slope_by_year"] = pd.DataFrame(yy).round(3)
    cc = []
    for cn, s in H.groupby("coin"):
        n, sl, t, my = slope_t(s, "pos10", "z1"); cc.append({"coin": cn, "n": n, "slope_z": sl, "t": t})
    out["down_1d_slope_by_coin"] = pd.DataFrame(cc).round(3)
    # day-clustered t for 1-day slope (sum residual*x per day)
    Hd = H[["pos10", "z1", "ts"]].dropna()
    x = -Hd.pos10.values; y = Hd.z1.values; xc = x - x.mean()
    b = (xc * (y - y.mean())).sum() / (xc ** 2).sum()
    e = y - y.mean() - b * xc
    sc = pd.Series(xc * e).groupby(Hd.ts.values).sum()
    se = np.sqrt((sc ** 2).sum()) / (xc ** 2).sum()
    out["down_1d_slope_dayclustered"] = pd.Series({"n": len(Hd), "days": sc.size, "slope": b, "t": b / se}).round(4)
    return out
