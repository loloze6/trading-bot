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
            b["n1"] = c.shift(-1) / c - 1
            b["n3"] = c.shift(-3) / c - 1
            b["r5back"] = c / c.shift(5) - 1
            b["s5"] = b["r5back"] / (mar * np.sqrt(5))
            b["inreg"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            b["pos_i"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    out = {}
    d3 = B[B["pos_i"] % 3 == 0].groupby("coin")["n3"].mean()
    B["x3"] = B["n3"] - B["coin"].map(d3)
    d1 = B.groupby("coin")["n1"].mean()
    B["x1"] = B["n1"] - B["coin"].map(d1)
    R = B[B["inreg"]].copy()
    # condition alone check: 5-day fall without sharp one-day fall, vs both
    R["deep5"] = R["s5"] <= R["s5"].quantile(0.33)
    R["sharp"] = R["scaled"] <= -1.0
    def st(g, col):
        x = g[col].dropna()
        return pd.Series({"n": len(x), "mean_%": 100*x.mean(),
                          "t": x.mean()/(x.std()/np.sqrt(len(x))) if len(x) > 2 else np.nan})
    tab = {}
    for name, m in {"deep5_only": R["deep5"] & ~R["sharp"], "sharp_only": ~R["deep5"] & R["sharp"],
                    "both": R["deep5"] & R["sharp"], "neither": ~R["deep5"] & ~R["sharp"]}.items():
        g = R[m]
        a = st(g, "x1"); b3 = st(g, "x3")
        tab[name] = pd.Series({"n": a["n"], "ex1_%": a["mean_%"], "t1": a["t"],
                               "n3": b3["n"], "ex3_%": b3["mean_%"], "t3": b3["t"]})
    out["condition_alone"] = pd.DataFrame(tab).T
    # crude books: graded weight = max(0,-scaled-thr) held H days, vs holding, on regime days
    res = {}
    for thr in [0.0, 1.0, 1.5]:
        for H in [1, 3]:
            Bc = B.copy()
            Bc["w"] = np.where(Bc["inreg"], np.clip(-Bc["scaled"] - thr, 0, 3), 0.0)
            Bc["held"] = Bc.groupby(["coin", "win"])["w"].transform(lambda s: s.rolling(H, min_periods=1).max())
            Bc["held"] = Bc["held"] / max(Bc.loc[Bc["held"] > 0, "held"].mean(), 1e-9)
            Bc["chg"] = Bc.groupby(["coin", "win"])["held"].diff().abs().fillna(0)
            Bc = Bc[Bc["inreg"] & Bc["n1"].notna()]
            Bc["r"] = Bc["held"] * Bc["n1"] - Bc["chg"] * 0.00135
            g = Bc.groupby(["win", "timestamp"])
            book = g["r"].mean(); hold = g["n1"].mean()
            res[f"thr{thr}_H{H}"] = pd.Series({"book_sh": book.mean()/book.std()*np.sqrt(365),
                                               "hold_sh": hold.mean()/hold.std()*np.sqrt(365),
                                               "share_held": (Bc["held"] > 0).mean(),
                                               "book_mean_%": 100*book.mean()})
    out["graded_books_net"] = pd.DataFrame(res).T
    return out
