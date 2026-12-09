def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            ts = pd.to_datetime(b["timestamp"], utc=True)
            c = b["close"].astype(float)
            r = c / c.shift(1) - 1
            nxt = c.shift(-1) / c - 1
            n3 = c.shift(-3) / c - 1
            sd = r.rolling(20, min_periods=15).std().shift(1)
            v = b["volume"].astype(float)
            vrel = np.log(v / v.shift(1).rolling(20, min_periods=10).median())
            rng = (b["high"].astype(float) - b["low"].astype(float))
            clv = (c - b["low"].astype(float)) / rng.replace(0, np.nan)
            dom = ts.dt.day
            last = (ts + pd.Timedelta(days=1)).dt.day == 1
            grid3 = (np.arange(len(b)) % 3) == 0
            df = pd.DataFrame({"coin": coin, "w": w, "day": ts.dt.floor("D").astype("int64"),
                               "r": r, "nxt": nxt, "n3": n3, "z": r / sd, "vrel": vrel, "clv": clv,
                               "tom": (last | (dom <= 3)), "grid3": grid3,
                               "reg": b["regime_trend"].astype(str) + "_" + b["regime_agitation"].astype(str),
                               "trend": b["regime_trend"].astype(str), "agit": b["regime_agitation"].astype(str),
                               "year": ts.dt.year})
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    cm = d.groupby("coin")["r"].mean()
    d["nex"] = d["nxt"] - d["coin"].map(cm)
    d["ex"] = d["r"] - d["coin"].map(cm)
    c3 = d.groupby("coin")["n3"].apply(lambda s: s[d.loc[s.index, "grid3"]].mean())
    d["n3ex"] = d["n3"] - d["coin"].map(c3)
    def ct(g, col):
        x = g.dropna(subset=[col])
        if len(x) < 3: return pd.Series({"n": len(x), "days": 0, "mean%": np.nan, "t_day": np.nan})
        m = x[col].mean()
        s = (x[col] - m).groupby(x["day"]).sum()
        K = len(s)
        se = np.sqrt((s ** 2).sum() * K / max(K - 1, 1)) / len(x)
        return pd.Series({"n": len(x), "days": K, "mean%": 100 * m, "t_day": m / se})
    out = {}
    f = d[(d.z < 0)].dropna(subset=["z", "nex"]).copy()
    f["zb"] = pd.cut(f.z, [-99, -2.5, -2, -1.5, -1, -0.5, 0])
    out["fall bucket next-day, day-clustered"] = f.groupby("zb").apply(lambda g: ct(g, "nex")).round(3)
    big = f[f.z <= -1.5]
    out["z<=-1.5 next-day by trend"] = big.groupby("trend").apply(lambda g: ct(g, "nex")).round(3)
    out["z<=-1.5 next-day by agitation"] = big.groupby("agit").apply(lambda g: ct(g, "nex")).round(3)
    out["z<=-1.5 next-day by year"] = big.groupby("year").apply(lambda g: ct(g, "nex")).round(3)
    out["z<=-1.5 next-day by coin"] = big.groupby("coin").apply(lambda g: ct(g, "nex")).round(3)
    out["z<=-1.5 next-day by tom"] = big.groupby("tom").apply(lambda g: ct(g, "nex")).round(3)
    big2 = big.dropna(subset=["vrel"]).copy()
    big2["vhi"] = big2.vrel > big2.vrel.median()
    out["z<=-1.5 next-day by volume above median"] = big2.groupby("vhi").apply(lambda g: ct(g, "nex")).round(3)
    big3 = big.dropna(subset=["clv"]).copy()
    big3["lowclose"] = big3.clv < 0.33
    out["z<=-1.5 next-day by close near low"] = big3.groupby("lowclose").apply(lambda g: ct(g, "nex")).round(3)
    rr = f.dropna(subset=["nex"])
    sl = stats.linregress(-rr.z, rr.nex)
    out["graded: nex on fall size (z<0)"] = pd.Series({"slope%perSD": 100 * sl.slope, "t": sl.slope / sl.stderr, "n": len(rr)}).round(3)
    g3 = d[d.grid3 & (d.z <= -1.5)]
    out["z<=-1.5 three-day excess on grid"] = ct(g3, "n3ex").round(3)
    up = d[d.z >= 1.5].dropna(subset=["nex"])
    out["z>=1.5 next-day by trend"] = up.groupby("trend").apply(lambda g: ct(g, "nex")).round(3)
    ra = d[d.reg == "rising_agitated"]
    out["rising agitated same-day tom vs other"] = ra.groupby("tom").apply(lambda g: ct(g, "ex")).round(3)
    out["rising agitated same-day tom by year"] = ra[ra.tom].groupby("year").apply(lambda g: ct(g, "ex")).round(3)
    out["all same-day tom vs other"] = d.groupby("tom").apply(lambda g: ct(g, "ex")).round(3)
    vv = d.dropna(subset=["vrel", "nex"]).copy()
    vv["vq"] = pd.qcut(vv.vrel, 5, labels=False)
    vv["sgn"] = np.sign(vv.r)
    out["next-day by own-volume quintile and day sign"] = vv.groupby(["vq", "sgn"]).apply(lambda g: ct(g, "nex")).round(3)
    return out
