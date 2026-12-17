def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r = c.pct_change()
            s20 = r.rolling(20, min_periods=20).std()
            z = r / s20
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            cl = (b["close"] - b["low"]) / rng
            f2 = c.shift(-2) / c - 1
            r5 = c / c.shift(5) - 1
            pos = np.arange(len(b))
            ts = pd.to_datetime(b["timestamp"])
            d = pd.DataFrame({
                "coin": coin, "win": w, "z": z, "cl": cl, "f2": f2,
                "z5": r5 / (s20 * np.sqrt(5)),
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "dow": ts.dt.dayofweek, "grid": (pos % 2 == 0),
                "fc": b["forecast"], "day": ts.dt.normalize()})
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    G = D[D["grid"] & D["f2"].notna()].copy()
    drift = G.groupby("coin")["f2"].mean()
    G["ex"] = G["f2"] - G["coin"].map(drift)
    G = G[G["z"].notna()]
    G["zb"] = pd.cut(G["z"], [-np.inf, -2, -1, -0.3, 0.3, 1, 2, np.inf])

    def summ(g):
        n = len(g); m = g["ex"].mean(); sd = g["ex"].std()
        return pd.Series({"n": n, "mean_ex_pct": 100 * m,
                          "t": m / (sd / np.sqrt(n)) if n > 2 and sd > 0 else np.nan})

    out = {}
    out["by trend x zbucket"] = G.groupby(["trend", "zb"], observed=True).apply(summ).round(3)
    out["by agit x zbucket (choppy)"] = G[G.trend == "choppy"].groupby(["agit", "zb"], observed=True).apply(summ).round(3)
    F = G[(G.z < -1)].copy()
    F["clb"] = pd.cut(F["cl"], [-0.01, 0.25, 0.5, 0.75, 1.01])
    out["falls z<-1: trend x close loc"] = F.groupby(["trend", "clb"], observed=True).apply(summ).round(3)
    U = G[(G.z > 1)].copy()
    U["clb"] = pd.cut(U["cl"], [-0.01, 0.25, 0.5, 0.75, 1.01])
    out["rises z>1: trend x close loc"] = U.groupby(["trend", "clb"], observed=True).apply(summ).round(3)
    G["z5b"] = pd.cut(G["z5"], [-np.inf, -2, -1, 0, 1, 2, np.inf])
    out["by trend x 5d scaled ret"] = G.groupby(["trend", "z5b"], observed=True).apply(summ).round(3)
    out["by dow all"] = G.groupby("dow").apply(summ).round(3)
    sl = {}
    for (t, a), g in G.groupby(["trend", "agit"]):
        if len(g) > 50:
            res = stats.linregress(g["z"].clip(-5, 5), g["ex"])
            sl[f"{t}-{a}"] = {"n": len(g), "slope_bps_per_z": 1e4 * res.slope, "t": res.slope / res.stderr}
    out["slope ex on z by regime"] = pd.DataFrame(sl).T.round(3)
    return out
