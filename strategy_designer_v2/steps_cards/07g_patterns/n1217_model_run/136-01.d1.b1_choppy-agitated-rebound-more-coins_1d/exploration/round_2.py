def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(20, min_periods=15).std()
            z = r / sd
            r5 = c / c.shift(5) - 1
            z5 = r5 / (sd * np.sqrt(5))
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            clv = (b["close"] - b["low"]) / rng
            wide = rng / c / sd
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)), "z": z, "z5": z5,
                               "clv": clv, "wide": wide, "sd": sd,
                               "trend": b["regime_trend"].astype(str), "agit": b["regime_agitation"].astype(str),
                               "year": ts.dt.year, "wd": ts.dt.weekday})
            for h in (1, 2, 3, 5):
                df["f%d" % h] = c.shift(-h) / c - 1
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    d["reg"] = d["trend"] + "_" + d["agit"]
    out = {}
    def summ(x):
        x = x.dropna(); n = len(x)
        return pd.Series({"n": n, "mean": x.mean(), "t": x.mean() / (x.std() / np.sqrt(n)) if n > 2 else np.nan})
    def grid(h):
        g = d[d.pos % h == 0].copy()
        dr = g.groupby("coin")["f%d" % h].mean()
        g["ex"] = g["f%d" % h] - g["coin"].map(dr)
        return g
    # A: choppy agitated, up days, horizons 1,2,3,5
    res = []
    for h in (1, 2, 3, 5):
        g = grid(h)
        for reg in ["choppy_agitated", "choppy_calm", "falling_agitated", "rising_agitated"]:
            gg = g[(g.reg == reg)].dropna(subset=["z", "ex"])
            up = gg[gg.z > 1]
            s = summ(up["ex"])
            sl = stats.linregress(gg["z"].clip(lower=0), gg["ex"])
            res.append((reg, h, s["n"], round(s["mean"], 4), round(s["t"], 2), round(sl.slope / sl.stderr, 2)))
    out["up days z>1 by regime and horizon (n,mean,t, slope t on z+)"] = pd.DataFrame(res, columns=["reg", "h", "n", "mean", "t", "slope_t_zpos"])
    # B: 5-day scaled move in choppy agitated, horizon 5 and 3
    res = []
    for h in (3, 5):
        g = grid(h)
        for reg in ["choppy_agitated", "choppy_calm", "falling_agitated", "falling_calm", "rising_agitated", "rising_calm"]:
            gg = g[g.reg == reg].dropna(subset=["z5", "ex"])
            sl = stats.linregress(gg["z5"], gg["ex"])
            lo = summ(gg[gg.z5 < -1]["ex"]); hi = summ(gg[gg.z5 > 1]["ex"])
            res.append((reg, h, len(gg), round(sl.slope / sl.stderr, 2), lo["n"], round(lo["mean"], 4), round(lo["t"], 2), hi["n"], round(hi["mean"], 4), round(hi["t"], 2)))
    out["5-day scaled move -> next h by regime"] = pd.DataFrame(res, columns=["reg", "h", "n", "slope_t", "n_lo", "lo_mean", "lo_t", "n_hi", "hi_mean", "hi_t"])
    # C: wide days (range vs sd) by regime, h=2, by close location
    g = grid(2)
    g["wb"] = pd.qcut(g["wide"], 3, labels=["narrow", "mid", "wide"])
    g["cb"] = pd.cut(g["clv"], [0, 0.33, 0.66, 1], include_lowest=True, labels=["low", "mid", "high"])
    out["h2 by agitation x width x close loc"] = g.groupby(["agit", "wb", "cb"])["ex"].apply(summ).unstack().round(4)
    # D: choppy agitated large up z>1 by year, h2
    ca = g[(g.reg == "choppy_agitated") & (g.z > 1)]
    out["choppy agitated up days h2 by year"] = ca.groupby("year")["ex"].apply(summ).unstack().round(4)
    # E: friday by regime h1
    g1 = grid(1)
    out["friday h1 by regime"] = g1[g1.wd == 4].groupby("reg")["ex"].apply(summ).unstack().round(4)
    return out
