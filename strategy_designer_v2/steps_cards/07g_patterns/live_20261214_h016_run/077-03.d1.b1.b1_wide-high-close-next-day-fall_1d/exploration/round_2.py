def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]; v = b["volume"]
            r1 = c.pct_change()
            vol30 = r1.rolling(30, min_periods=20).std()
            df = pd.DataFrame({
                "coin": coin, "win": w, "i": np.arange(len(b)),
                "ts": pd.to_datetime(b["timestamp"]),
                "nxt": c.shift(-1) / c - 1,
                "nxt2": c.shift(-2) / c - 1,
                "nxt3": c.shift(-3) / c - 1,
                "r1z": r1 / vol30,
                "r3z": (c / c.shift(3) - 1) / vol30,
                "r10": c / c.shift(10) - 1,
                "rng": (h - l) / c / vol30,
                "loc": ((c - l) / (h - l)).where(h > l),
                "uw": ((h - np.maximum(c, o)) / (h - l)).where(h > l),
                "vz": v / v.rolling(20, min_periods=10).mean(),
                "pos": b["postRebalance_current_allocation"],
                "tr": b["regime_trend"], "ag": b["regime_agitation"],
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    m1 = d.groupby("coin")["nxt"].mean()
    m2 = d[d.i % 2 == 0].groupby("coin")["nxt2"].mean()
    m3 = d[d.i % 3 == 0].groupby("coin")["nxt3"].mean()
    d["u1"] = -(d["nxt"] - d["coin"].map(m1))
    d["u2"] = -(d["nxt2"] - d["coin"].map(m2))
    d["u3"] = -(d["nxt3"] - d["coin"].map(m3))
    ca = d[(d.tr == "choppy") & (d.ag == "agitated")].copy()
    ca["day"] = ca.ts.dt.floor("D")
    out = {}

    def ct(x, col):
        x = x.dropna(subset=[col])
        if len(x) < 5:
            return pd.Series({"n": len(x), "mean": np.nan, "t": np.nan})
        s = x.groupby("day")[col].sum()
        return pd.Series({"n": len(x), "days": len(s), "mean": x[col].mean(),
                          "t": s.mean() / (s.std(ddof=1) / np.sqrt(len(s)))})

    # up days graded by r1z, horizons 1 (all), 2,3 (grid)
    up = ca[ca.r1z > 0].copy()
    up["q"] = pd.qcut(up.r1z, 4, labels=False)
    res = {}
    for q in range(4):
        g = up[up.q == q]
        res[f"up_q{q}_h1"] = ct(g, "u1")
        res[f"up_q{q}_h2"] = ct(g[g.i % 2 == 0], "u2")
        res[f"up_q{q}_h3"] = ct(g[g.i % 3 == 0], "u3")
    out["up_day_size_short_unusual"] = pd.DataFrame(res).T

    # among up days: interactions
    big = up[up.q >= 2]
    res = {}
    for name, cond in {
        "big_up_closehigh(loc>.75)": big.loc > 0.75,
        "big_up_closemid(loc<=.75)": big.loc <= 0.75,
        "big_up_upperwick_hi": big.uw > big.uw.median(),
        "big_up_upperwick_lo": big.uw <= big.uw.median(),
        "big_up_hivol": big.vz > big.vz.median(),
        "big_up_lovol": big.vz <= big.vz.median(),
        "big_up_after_fall10": big.r10 < 0,
        "big_up_after_rise10": big.r10 >= 0,
        "big_up_r3z_hi": big.r3z > big.r3z.median(),
        "big_up_r3z_lo": big.r3z <= big.r3z.median(),
    }.items():
        res[name] = ct(big[cond], "u1")
    out["big_up_splits_h1"] = pd.DataFrame(res).T

    # spearman of graded r1z among up days, and r3z among all ca
    x = up.dropna(subset=["u1"])
    out["rho_r1z_up"] = stats.spearmanr(x.r1z, x.u1)[0]
    x = ca.dropna(subset=["u1", "r3z"])
    out["rho_r3z_all"] = stats.spearmanr(x.r3z, x.u1)[0]
    # by window split of big-up short unusual (stability)
    bb = big.dropna(subset=["u1"])
    out["big_up_by_year"] = bb.groupby(bb.ts.dt.year)["u1"].agg(["size", "mean"])
    out["big_up_by_coin"] = bb.groupby("coin")["u1"].agg(["size", "mean"])
    # book: gain on days in position by year
    ins = ca[ca.pos.abs() > 1e-6].dropna(subset=["nxt"])
    out["book_by_year"] = ins.groupby(ins.ts.dt.year).apply(lambda s: pd.Series({"n": len(s), "gain": (s.pos * s.nxt).mean()}))
    return out
