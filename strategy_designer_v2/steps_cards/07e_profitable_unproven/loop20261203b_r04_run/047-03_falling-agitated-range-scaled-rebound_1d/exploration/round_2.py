def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, ws in bars.items():
        for w, b in ws.items():
            b = b.copy().reset_index(drop=True)
            b["ts"] = pd.to_datetime(b["timestamp"])
            c = b["close"].astype(float)
            rng = (b["high"] - b["low"]).astype(float).rolling(30, min_periods=20).mean()
            b["z"] = (c - c.shift(1)) / rng
            b["alloc"] = b["postRebalance_current_allocation"].astype(float)
            b["inreg"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            for h in (1, 2, 3, 5):
                b[f"f{h}"] = c.shift(-h) / c - 1
                b[f"g{h}"] = (np.arange(len(b)) % h == 0)
            b["r_next"] = b["f1"]
            b["coin"] = coin; b["win"] = w; b["year"] = b["ts"].dt.year
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    mean_h = {h: B[B[f"g{h}"]].groupby("coin")[f"f{h}"].mean() for h in (1, 2, 3, 5)}
    out = {}
    def clt(G, col):
        d = G.groupby("ts")[col].apply(lambda x: (x - G[col].mean()).sum())
        n = len(d); se = np.sqrt((d ** 2).sum() * n / (n - 1)) / len(G)
        return G[col].mean() / se, n
    res = []
    for h in (1, 2, 3, 5):
        G = B[B["inreg"] & B[f"g{h}"] & B[f"f{h}"].notna() & B["z"].notna()].copy()
        G["ex"] = G[f"f{h}"] - G["coin"].map(mean_h[h])
        G["tot"] = G[f"f{h}"]
        F = G[G["z"] < 0].copy()
        F["zb"] = pd.qcut(F["z"], 3, labels=["big", "mid", "small"])
        for zb, g in F.groupby("zb", observed=True):
            t, nd = clt(g, "ex")
            res.append({"h": h, "grp": f"fall_{zb}", "n": len(g), "days": nd, "z_mean": g["z"].mean(),
                        "ex_pct": g["ex"].mean() * 100, "tot_pct": g["tot"].mean() * 100, "t_day": t})
        sl = stats.linregress(-F["z"], F["ex"])
        res.append({"h": h, "grp": "falls_slope_on_size", "n": len(F), "ex_pct": sl.slope * 100, "t_day": sl.slope / sl.stderr})
        U = G[G["z"] >= 0]
        t, nd = clt(U, "ex")
        res.append({"h": h, "grp": "up_days", "n": len(U), "days": nd, "ex_pct": U["ex"].mean() * 100,
                    "tot_pct": U["tot"].mean() * 100, "t_day": t})
    out["falls_terciles"] = pd.DataFrame(res)
    # big-fall next-day rebound robustness
    G = B[B["inreg"] & B["f1"].notna() & B["z"].notna()].copy()
    G["ex"] = G["f1"] - G["coin"].map(mean_h[1])
    G["big"] = G["z"] <= -0.5
    out["big_by_window"] = G[G["big"]].groupby("win").agg(n=("ex", "size"), ex_pct=("ex", lambda x: x.mean() * 100))
    out["big_by_coin"] = G[G["big"]].groupby("coin").agg(n=("ex", "size"), ex_pct=("ex", lambda x: x.mean() * 100))
    out["rest_by_window"] = G[~G["big"]].groupby("win").agg(n=("ex", "size"), ex_pct=("ex", lambda x: x.mean() * 100))
    # book gain after big fall vs others
    G["gross"] = G["alloc"] * G["r_next"]
    out["book_after"] = G.groupby("big").agg(n=("gross", "size"), gross_sum=("gross", "sum"),
                                             alloc=("alloc", "mean"), rnext_bps=("r_next", lambda x: x.mean() * 1e4))
    # outside regime, same big-fall rebound (for theme check)
    O = B[~B["inreg"] & B["f1"].notna() & B["z"].notna()].copy()
    O["ex"] = O["f1"] - O["coin"].map(mean_h[1])
    O["zb"] = pd.cut(O["z"], [-99, -0.5, -0.2, 0, 0.2, 0.5, 99])
    out["outside_regime_h1"] = O.groupby("zb", observed=True).agg(n=("ex", "size"), ex_pct=("ex", lambda x: x.mean() * 100),
                                                                 t=("ex", lambda x: x.mean() / x.std() * np.sqrt(len(x))))
    return out
