def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd20 = r1.rolling(20).std()
            hi = b["high"].astype(float).rolling(10).max(); lo = b["low"].astype(float).rolling(10).min()
            pos10 = (c - lo) / (hi - lo)
            hi20 = b["high"].astype(float).rolling(20).max(); lo20 = b["low"].astype(float).rolling(20).min()
            pos20 = (c - lo20) / (hi20 - lo20)
            prior10 = c.shift(1) / c.shift(11) - 1
            reg = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            n = len(b)
            for h in (1, 2, 3, 5):
                fwd = c.shift(-h) / c - 1
                grid = (np.arange(n) % h) == 0
                df = pd.DataFrame({"coin": coin, "w": w, "h": h, "fwd": fwd, "r1": r1,
                                   "z": -r1 / sd20, "pos10": pos10, "pos20": pos20,
                                   "prior10": prior10, "reg": reg, "grid": grid,
                                   "year": pd.to_datetime(b["timestamp"]).dt.year})
                rows.append(df[grid])
    d = pd.concat(rows)
    d = d.dropna(subset=["fwd"])
    # coin mean over all windows per horizon (grid)
    d["drift"] = d.groupby(["coin", "h"])["fwd"].transform("mean")
    d["ex"] = d["fwd"] - d["drift"]
    out = {}
    def slope(sub, x):
        sub = sub.dropna(subset=[x, "ex"])
        if len(sub) < 20: return (len(sub), np.nan, np.nan, np.nan)
        res = stats.linregress(sub[x], sub["ex"])
        return (len(sub), res.slope, res.slope / res.stderr, sub["ex"].mean())
    tab = []
    rg = d[d.reg]
    for h in (1, 2, 3, 5):
        s = rg[rg.h == h]
        down = s[s.r1 < 0]; up = s[s.r1 > 0]
        dslide = down[down.prior10 < 0]
        for name, sub, x in [("down_z", down, "z"), ("downslide_z", dslide, "z"),
                             ("down_pos10", down, "pos10"), ("up_pos10", up, "pos10"),
                             ("down_pos20", down, "pos20"), ("all_pos10", s, "pos10"),
                             ("all_prior10", s, "prior10"), ("down_prior10", down, "prior10"),
                             ("all_r1", s, "r1")]:
            n_, sl, t, m = slope(sub, x)
            tab.append({"h": h, "test": name, "n": n_, "slope": sl, "t": t, "mean_ex_%": m * 100 if m == m else m})
    out["slopes"] = pd.DataFrame(tab)
    # quintiles of pos10 on down days, h=2 and 5
    q = []
    for h in (2, 5):
        s = rg[(rg.h == h) & (rg.r1 < 0)].dropna(subset=["pos10"]).copy()
        s["qb"] = pd.qcut(s["pos10"], 4, labels=False, duplicates="drop")
        g = s.groupby("qb")["ex"].agg(["count", "mean", "std"])
        g["t"] = g["mean"] / (g["std"] / np.sqrt(g["count"])); g["h"] = h
        q.append(g.reset_index())
    out["down_pos10_quartiles"] = pd.concat(q)
    q = []
    for h in (2, 5):
        s = rg[(rg.h == h) & (rg.r1 < 0)].dropna(subset=["prior10"]).copy()
        s["qb"] = pd.qcut(s["prior10"], 4, labels=False, duplicates="drop")
        g = s.groupby("qb")["ex"].agg(["count", "mean", "std"])
        g["t"] = g["mean"] / (g["std"] / np.sqrt(g["count"])); g["h"] = h
        q.append(g.reset_index())
    out["down_prior10_quartiles"] = pd.concat(q)
    s = rg[(rg.h == 2) & (rg.r1 < 0)]
    out["by_coin_h2_down"] = s.groupby("coin").apply(lambda x: pd.Series(slope(x, "z"), index=["n", "slope", "t", "mean_ex"]))
    out["by_year_h2_down"] = s.groupby("year").apply(lambda x: pd.Series(slope(x, "z"), index=["n", "slope", "t", "mean_ex"]))
    out["coins"] = ", ".join(sorted(data["bars"].keys()))
    return out
