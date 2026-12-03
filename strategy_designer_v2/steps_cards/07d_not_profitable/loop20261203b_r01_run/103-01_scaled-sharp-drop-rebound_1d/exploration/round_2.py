def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c / c.shift(1) - 1
            mar = r1.abs().rolling(20, min_periods=20).mean()
            b["scaled"] = r1 / mar
            b["r1"] = r1
            for h in [1, 2, 3, 5]:
                b[f"n{h}"] = c.shift(-h) / c - 1
            b["d2_3"] = c.shift(-3) / c.shift(-1) - 1
            b["inreg"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            b["r5back"] = c / c.shift(5) - 1
            b["coin"] = coin; b["win"] = w
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    out = {}
    drift = {h: B.groupby("coin")[f"n{h}"].mean() for h in [1, 2, 3, 5]}
    for h in [1, 2, 3, 5]:
        B[f"x{h}"] = B[f"n{h}"] - B["coin"].map(drift[h])
    R = B[B["inreg"]].copy()
    R["sb"] = pd.cut(R["scaled"], [-50, -2, -1.5, -1, -0.5, 0, 50])
    def summ(g):
        d = {"n": len(g)}
        for h in [1, 2, 3, 5]:
            x = g[f"x{h}"].dropna()
            d[f"ex{h}_%"] = 100 * x.mean()
            d[f"t{h}"] = x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan
        x = g["d2_3"].dropna()
        d["day2_3_%"] = 100 * x.mean()
        d["t_day2_3"] = x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan
        return pd.Series(d)
    out["regime_by_scaled_horizons"] = R.groupby("sb", observed=True).apply(summ)
    # same deep falls outside the regime
    O = B[~B["inreg"] & (B["regime_trend"] != "unknown") & (B["regime_agitation"] != "unknown")].copy()
    O["sb"] = pd.cut(O["scaled"], [-50, -2, -1.5, -1, -0.5, 0, 50])
    out["outside_regime_by_scaled"] = O.groupby("sb", observed=True).apply(summ)
    # deep falls by window (regime), 3-day excess
    D = R[R["scaled"] <= -1.5]
    out["deep_by_window"] = D.groupby("win").apply(lambda g: pd.Series({
        "n": len(g), "ex1_%": 100*g["x1"].mean(), "ex3_%": 100*g["x3"].mean()}))
    # graded within deep falls: prior 5-day fall
    D2 = R[R["scaled"] <= -1.0].copy()
    D2["pb"] = pd.qcut(D2["r5back"], 3, labels=["deep5d", "mid5d", "up5d"])
    out["falls_by_prior5d"] = D2.groupby("pb", observed=True).apply(summ)
    # crude books on regime days: hold 1 vs 3 days after scaled<=-1, daily returns
    res = {}
    for H in [1, 3, 5]:
        daily = []
        for (coin, w), g in R.groupby(["coin", "win"]):
            pass
        # per bar long flag: any signal in last H bars (within same coin/window, regime bars)
        Bc = B.copy()
        Bc["sig"] = (Bc["inreg"] & (Bc["scaled"] <= -1.0)).astype(float)
        Bc["held"] = Bc.groupby(["coin", "win"])["sig"].transform(lambda s: s.rolling(H, min_periods=1).max())
        Bc = Bc[Bc["inreg"] & Bc["n1"].notna()]
        g = Bc.groupby(["win", "timestamp"])
        book = g.apply(lambda x: (x["held"] * x["n1"]).mean())
        hold = g["n1"].mean()
        res[f"H{H}"] = pd.Series({"book_sharpe": book.mean()/book.std()*np.sqrt(365),
                                  "hold_sharpe": hold.mean()/hold.std()*np.sqrt(365),
                                  "share_held": Bc["held"].mean(), "days": len(book)})
    out["crude_books"] = pd.DataFrame(res)
    return out
