def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); o=b["open"].astype(float)
            h = b["high"].astype(float); l = b["low"].astype(float)
            r1 = c.pct_change()
            sd = r1.rolling(30, min_periods=20).std()
            rng = (h - l) / c.shift(1)
            mrng = rng.rolling(30, min_periods=20).mean()
            df = pd.DataFrame({
                "coin": coin, "w": w, "pos": np.arange(len(b)),
                "r1": r1, "z": r1 / sd, "rr": rng / mrng,
                "clv": (c - l) / (h - l).replace(0, np.nan),
                "fa": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
                "trend": b["regime_trend"], "ag": b["regime_agitation"],
                "alloc": b["postRebalance_current_allocation"].astype(float),
            })
            for H in (1, 2, 3, 5, 10):
                df[f"f{H}"] = c.shift(-H) / c - 1
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    # coin mean daily drift over all windows (non-overlap 1d = all)
    mu = d.groupby("coin")["f1"].mean()
    d["mu"] = d["coin"].map(mu)
    for H in (1, 2, 3, 5, 10):
        d[f"u{H}"] = d[f"f{H}"] - (1 + d["mu"]) ** H + 1
    d["prod"] = np.where(d["r1"] > 0, d["z"] * d["rr"], 0)
    out = {}
    fa = d[d["fa"]].dropna(subset=["z", "rr", "f1"])
    up = fa[fa["r1"] > 0].copy()
    dn = fa[fa["r1"] <= 0].copy()

    def summ(g, col):
        x = g[col].dropna()
        return pd.Series({"n": len(x), "mean%": 100 * x.mean(),
                          "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan,
                          "up_share": (x > 0).mean()})
    # horizon by up/down, non overlapping grid
    res = []
    for H in (1, 2, 3, 5, 10):
        for nm, g in (("up", up), ("down", dn), ("all_fa", fa)):
            gg = g[g["pos"] % H == 0]
            s = summ(gg, f"u{H}"); s["H"] = H; s["grp"] = nm
            res.append(s)
    out["unusual move by horizon (+ = rise)"] = pd.DataFrame(res)
    # quintiles of product among up days
    up["q"] = pd.qcut(up["prod"], 5, labels=False)
    out["up days by product quintile, next 1d unusual"] = up.groupby("q").apply(lambda g: summ(g, "u1"))
    out["up days by product quintile, next 3d (grid)"] = up[up["pos"] % 3 == 0].groupby("q").apply(lambda g: summ(g, "u3"))
    # 2x2 rise size vs range
    up["zq"] = pd.qcut(up["z"], 3, labels=["smallR", "midR", "bigR"])
    up["rq"] = pd.qcut(up["rr"], 3, labels=["narrow", "mid", "wide"])
    out["up: rise tercile x range tercile, mean next1d unusual %"] = up.pivot_table(index="zq", columns="rq", values="u1", aggfunc=lambda x: 100 * x.mean())
    out["up: rise x range counts"] = up.pivot_table(index="zq", columns="rq", values="u1", aggfunc="count")
    # close location on up days
    up["cq"] = pd.qcut(up["clv"], 3, labels=["closeLow", "closeMid", "closeHigh"])
    out["up days by close location, next1d"] = up.groupby("cq").apply(lambda g: summ(g, "u1"))
    out["up days by coin, next1d"] = up.groupby("coin").apply(lambda g: summ(g, "u1"))
    out["up days by window, next1d"] = up.groupby("w").apply(lambda g: summ(g, "u1"))
    # down days in fa by size of fall x range
    dn["q"] = pd.qcut(-dn["z"] * dn["rr"], 5, labels=False)
    out["down days by fall*range quintile, next1d"] = dn.groupby("q").apply(lambda g: summ(g, "u1"))
    # slope regressions
    sl = stats.linregress(up["prod"], up["u1"])
    out["up: slope u1 on prod, t"] = f"{sl.slope:.5f} t={sl.slope/sl.stderr:.2f} n={len(up)}"
    return out
