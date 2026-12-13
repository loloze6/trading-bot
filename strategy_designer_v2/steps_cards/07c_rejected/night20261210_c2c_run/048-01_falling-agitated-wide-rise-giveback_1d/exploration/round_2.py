def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); o = b["open"].astype(float)
            h = b["high"].astype(float); l = b["low"].astype(float)
            r1 = c.pct_change()
            sd = r1.rolling(30, min_periods=20).std()
            rng = (h - l) / c.shift(1)
            mrng = rng.rolling(30, min_periods=20).mean()
            wick = (h - np.maximum(c, o)) / c.shift(1)
            df = pd.DataFrame({
                "coin": coin, "w": w, "pos": np.arange(len(b)),
                "r1": r1, "z": r1 / sd, "rr": rng / mrng,
                "wk": wick / mrng,
                "clv": (c - l) / (h - l).replace(0, np.nan),
                "fa": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
            })
            for H in (1, 3):
                df[f"f{H}"] = c.shift(-H) / c - 1
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    mu = d.groupby("coin")["f1"].mean()
    d["mu"] = d["coin"].map(mu)
    for H in (1, 3):
        d[f"u{H}"] = d[f"f{H}"] - (1 + d["mu"]) ** H + 1
    fa = d[d["fa"]].dropna(subset=["z", "rr", "f1", "wk"]).copy()

    def summ(g, col):
        x = g[col].dropna()
        return pd.Series({"n": len(x), "mean%": 100 * x.mean(),
                          "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan,
                          "up_share": (x > 0).mean()})
    out = {}
    fa["wq"] = pd.qcut(fa["wk"], 5, labels=False)
    out["fa all days by upper wick quintile, u1"] = fa.groupby("wq").apply(lambda g: summ(g, "u1"))
    g3 = fa[fa["pos"] % 3 == 0]
    out["fa by upper wick quintile, u3 grid"] = g3.groupby("wq").apply(lambda g: summ(g, "u3"))
    fa["cq"] = pd.qcut(fa["clv"], 5, labels=False)
    out["fa all days by close location quintile, u1"] = fa.groupby("cq").apply(lambda g: summ(g, "u1"))
    # wick * range product
    fa["wr"] = (1 - fa["clv"]) * fa["rr"]
    fa["wrq"] = pd.qcut(fa["wr"], 5, labels=False)
    out["fa by (1-clv)*range quintile, u1"] = fa.groupby("wrq").apply(lambda g: summ(g, "u1"))
    out["fa by (1-clv)*range quintile, u3 grid"] = fa[fa["pos"] % 3 == 0].groupby("wrq").apply(lambda g: summ(g, "u3"))
    # small-rise-wide-range on up days: rr - z continuous
    up = fa[fa["r1"] > 0].copy()
    up["ex"] = up["rr"] / up["z"].clip(lower=0.1)
    up["eq"] = pd.qcut(up["ex"], 4, labels=False)
    out["up: range per unit rise quartile, u1"] = up.groupby("eq").apply(lambda g: summ(g, "u1"))
    # up-day product continuation by window, 3d grid
    up["prod"] = up["z"] * up["rr"]
    sl = stats.linregress(fa["wk"], fa["u1"])
    out["fa slope u1 on wick"] = f"{sl.slope:.5f} t={sl.slope/sl.stderr:.2f} n={len(fa)}"
    gg = fa[fa["pos"] % 3 == 0].dropna(subset=["u3"])
    sl = stats.linregress(gg["wk"], gg["u3"])
    out["fa slope u3 on wick (grid)"] = f"{sl.slope:.5f} t={sl.slope/sl.stderr:.2f} n={len(gg)}"
    ug = up[up["pos"] % 3 == 0].dropna(subset=["u3"])
    sl = stats.linregress(ug["prod"], ug["u3"])
    out["up slope u3 on prod (grid)"] = f"{sl.slope:.5f} t={sl.slope/sl.stderr:.2f} n={len(ug)}"
    out["up u3 grid by coin"] = ug.groupby("coin").apply(lambda g: summ(g, "u3"))
    out["up u3 grid by window"] = ug.groupby("w").apply(lambda g: summ(g, "u3"))
    return out
