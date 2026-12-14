def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 10
    rows = []
    for coin, wins in data["bars"].items():
        allret = []
        per = []
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r = c.pct_change()
            f = c.shift(-H) / c - 1
            b["fwd"] = f
            b["ret1"] = r
            b["ret5"] = c / c.shift(5) - 1
            b["ret20"] = c / c.shift(20) - 1
            b["ret60"] = c / c.shift(60) - 1
            sd = r.rolling(20).std()
            b["z5"] = b["ret5"] / (sd * np.sqrt(5))
            b["z20"] = b["ret20"] / (sd * np.sqrt(20))
            b["z1"] = r / sd
            hi20 = c.rolling(20).max(); lo20 = c.rolling(20).min()
            b["pos20"] = (c - lo20) / (hi20 - lo20)
            hi60 = c.rolling(60).max()
            b["dd60"] = c / hi60 - 1
            v = b["volume"].astype(float)
            b["vsurge"] = np.log(v.rolling(5).mean() / v.rolling(60).mean())
            rng = (b["high"] - b["low"]).astype(float)
            b["clv"] = (c - b["low"]) / rng.replace(0, np.nan)
            b["volratio"] = r.rolling(10).std() / r.rolling(60).std()
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            g = b.iloc[::H].copy()
            g["coin"] = coin; g["win"] = w
            allret.append(g["fwd"].dropna())
            per.append(g)
        m = pd.concat(allret).mean() if allret else np.nan
        for g in per:
            g["ex"] = g["fwd"] - m
            rows.append(g)
    G = pd.concat(rows)
    G["reg"] = G["regime_trend"].astype(str) + " " + G["regime_agitation"].astype(str)
    out = {}
    out["cases by regime"] = G.groupby("reg")["ex"].agg(["count", "mean"])
    CA = G[(G["reg"] == "choppy agitated")].dropna(subset=["ex"])
    out["CA n"] = len(CA)
    feats = ["z1", "z5", "z20", "ret5", "ret20", "ret60", "pos20", "dd60", "vsurge", "clv", "volratio"]
    res = []
    for ft in feats:
        d = CA.dropna(subset=[ft])
        if len(d) < 20: continue
        sl = stats.linregress(d[ft], d["ex"])
        q = pd.qcut(d[ft], 3, labels=False, duplicates="drop")
        mm = d.groupby(q)["ex"].mean()
        res.append([ft, len(d), sl.slope / sl.stderr, mm.iloc[0], mm.iloc[-1]])
    out["CA feature slope t, low/high tercile ex"] = pd.DataFrame(res, columns=["feat", "n", "t", "lowT", "highT"])
    # same in other regimes for z5, ret20, ret60, pos20
    res2 = []
    for reg, d0 in G.dropna(subset=["ex"]).groupby("reg"):
        for ft in ["z5", "z20", "ret60", "pos20", "dd60", "volratio"]:
            d = d0.dropna(subset=[ft])
            if len(d) < 30: continue
            sl = stats.linregress(d[ft], d["ex"])
            res2.append([reg, ft, len(d), round(sl.slope / sl.stderr, 2)])
    out["slope t by regime"] = pd.DataFrame(res2, columns=["reg", "feat", "n", "t"])
    out["CA by weekday"] = CA.groupby("wd")["ex"].agg(["count", "mean"])
    out["CA by year"] = CA.assign(y=pd.to_datetime(CA["timestamp"]).dt.year).groupby("y")["ex"].agg(["count", "mean"])
    out["CA by coin"] = CA.groupby("coin")["ex"].agg(["count", "mean"])
    # forecast active cases
    act = CA[CA["forecast"] < 0]
    out["CA forecast<0 ex mean,n"] = f"{act['ex'].mean():.4f}, {len(act)}"
    # book days
    D = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            D.append(d.assign(coin=coin, win=w))
    D = pd.concat(D)
    out["book_return by window"] = D.groupby("win")["book_return"].agg(["count", "sum"]).round(4)
    return out
