def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 10
    rows = []
    drift = {}
    usual = {}
    for coin, wins in data["bars"].items():
        grid = []
        for w, b in wins.items():
            c = b["close"].astype(float).reset_index(drop=True)
            f = c.shift(-H) / c - 1
            grid.append(f.iloc[::H].dropna())
        g = pd.concat(grid)
        drift[coin] = g.mean(); usual[coin] = g.std()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            v = r1.rolling(20).std()
            d = pd.DataFrame({
                "coin": coin, "win": w,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "z1": r1 / v, "z1lag2": (r1 / v).shift(2),
                "z2": (c / c.shift(2) - 1) / v,
                "z5": (c / c.shift(5) - 1) / v,
                "fwd": c.shift(-H) / c - 1,
                "fwd3": c.shift(-3) / c - 1,
                "trend": b["regime_trend"].values, "agit": b["regime_agitation"].values,
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "pos": b["postRebalance_current_allocation"].astype(float),
                "fc": b["forecast"].astype(float),
            })
            d["ex"] = d["fwd"] - drift[coin]
            d["exs"] = d["ex"] / usual[coin]
            d["i"] = np.arange(len(d))
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)

    def greedy(sub):
        keep = []
        for (cn, wn), s in sub.groupby(["coin", "win"]):
            last = -10**9
            for idx, i in zip(s.index, s["i"]):
                if i - last >= H:
                    keep.append(idx); last = i
        return sub.loc[keep]

    def stat(sub, col="ex", sign=1):
        sub = sub.dropna(subset=[col])
        if len(sub) < 3: return pd.Series({"n": len(sub)})
        s = greedy(sub)
        x = sign * s[col]
        dev = (x - x.mean()).groupby(s["day"]).sum()
        nd = len(dev)
        se = np.sqrt((dev**2).sum()) / len(x) * np.sqrt(nd / max(nd - 1, 1))
        return pd.Series({"n": len(x), "days": nd, "mean%": 100 * x.mean(),
                          "t": x.mean() / se if se > 0 else np.nan,
                          "hit": (x > 0).mean()})

    out = {}
    D["reg"] = D["trend"].astype(str) + "_" + D["agit"].astype(str)
    ev = D[D["z1lag2"] <= -2].copy()
    ev["path"] = np.where(ev["z2"] < 0, "slide", "rebound")
    out["sharpfall_t-2_by_agit_path"] = ev.groupby(["agit", "path"]).apply(stat)
    out["sharpfall_t-2_calm_by_trend_path"] = ev[ev.agit == "calm"].groupby(["trend", "path"]).apply(stat)
    ev["zq"] = pd.cut(ev["z2"], [-99, -2, -1, 0, 1, 99])
    out["sharpfall_t-2_calm_by_z2bin"] = ev[ev.agit == "calm"].groupby("zq").apply(stat)
    sf = D[D["z1"] <= -2]
    out["sharpfall_day_by_reg"] = sf.groupby("reg").apply(stat)
    sr = D[D["z1"] >= 2]
    out["sharprise_day_by_reg"] = sr.groupby("reg").apply(stat)
    # two-day slide without sharp fall, calm
    ns = D[(D.agit == "calm") & (D["z1lag2"] > -1) & (D["z2"] < -1.5)]
    out["calm_slide_no_sharpfall"] = stat(ns).to_frame().T
    # 5-day stretch deciles all regimes
    D["z5q"] = pd.qcut(D["z5"], 5)
    out["z5_quintile_by_agit"] = D.groupby(["agit", "z5q"]).apply(stat)
    # weekday daily returns
    D["r1n"] = D.groupby(["coin", "win"])["fwd3"].transform(lambda s: s) # placeholder
    dd = []
    for coin, wins in data["days"].items():
        for w, t in wins.items():
            t = t.copy(); t["coin"] = coin
            dd.append(t)
    DD = pd.concat(dd)
    DD["wd"] = pd.to_datetime(DD["day"]).dt.weekday
    g = DD.groupby("wd")["coin_return"]
    out["weekday_coin_ret"] = pd.DataFrame({"mean%": 100 * g.mean(), "t": g.mean() / (g.std() / np.sqrt(g.count())), "n": g.count()})
    # book by regime
    D["nr"] = D.groupby(["coin", "win"])["fwd"].transform(lambda s: s)  # unused
    out["active_bars"] = int((D["pos"] != 0).sum())
    return out
