def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    H = [5, 10]
    drift = {}
    for coin, ws in bars.items():
        for h in H:
            vals = []
            for w, df in ws.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                vals += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(vals)
    rows = []
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            r1 = c.pct_change()
            sw = r1.rolling(20, min_periods=10).std()
            d = pd.DataFrame({
                "coin": coin, "w": w, "pos": np.arange(len(df)),
                "year": pd.to_datetime(df["timestamp"]).dt.year,
                "rc": (df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm"),
                "r1": r1, "r5": c.pct_change(5), "fc": df["forecast"],
                "z1": r1 / sw.shift(1),
                "day": pd.to_datetime(df["timestamp"]).dt.floor("D"),
                "alloc": df["postRebalance_current_allocation"],
            })
            for h in H:
                d[f"f{h}"] = c.shift(-h) / c - 1 - drift[(coin, h)]
                d[f"t{h}"] = c.shift(-h) / c - 1
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    R = A[A.rc]
    out = {}

    def slope_t(df, x, y):
        df = df[[x, y, "day"]].dropna()
        if len(df) < 15:
            return (np.nan, np.nan, len(df))
        X = df[x] - df[x].mean()
        b = (X * df[y]).sum() / (X ** 2).sum()
        e = df[y] - df[y].mean() - b * X
        g = (X * e).groupby(df["day"]).sum()
        se = np.sqrt((g ** 2).sum()) / (X ** 2).sum()
        return (b, b / se, len(df))

    G10 = R[R.pos % 10 == 0]
    G5 = R[R.pos % 5 == 0]
    tab = []
    for nm, G, h in [("g10", G10, 10), ("g5", G5, 5)]:
        for x in ["fc", "r5", "r1"]:
            b, t, n = slope_t(G, x, f"f{h}")
            tab.append({"grid": nm, "x": x, "slope": b, "t": t, "n": n})
        Gp = G[G.r5 > 0]
        b, t, n = slope_t(Gp, "r5", f"f{h}"); tab.append({"grid": nm, "x": "r5_pos_only", "slope": b, "t": t, "n": n})
        Gp = G[G.r1 > 0]
        b, t, n = slope_t(Gp, "r1", f"f{h}"); tab.append({"grid": nm, "x": "r1_pos_only", "slope": b, "t": t, "n": n})
    out["slopes"] = pd.DataFrame(tab)
    out["corr_fc_r5"] = float(G10[["fc", "r5"]].dropna().corr().iloc[0, 1])
    # sign of forecast vs r5
    out["fc_sign_vs_r5_sign"] = pd.crosstab(np.sign(G10["fc"]), np.sign(G10["r5"]))
    # r1 quintiles on 5-day grid, total and excess
    g = G5.dropna(subset=["r1", "f5"]).copy()
    g["q"] = pd.qcut(g["r1"], 5, labels=False)
    out["r1_q_f5"] = g.groupby("q").agg(r1=("r1", "mean"), f5=("f5", "mean"), t5=("t5", "mean"), n=("f5", "size"))
    out["r1_f5_by_year"] = pd.DataFrame([dict(zip(["slope", "t", "n"], slope_t(gg, "r1", "f5")), year=k) for k, gg in G5.groupby("year")])
    out["r1_f5_by_coin"] = pd.DataFrame([dict(zip(["slope", "t", "n"], slope_t(gg, "r1", "f5")), coin=k) for k, gg in G5.groupby("coin")])
    # use every rc bar r1 h5 with all 5 grid offsets, averaged t
    ts = []
    for off in range(5):
        Go = R[R.pos % 5 == off]
        b, t, n = slope_t(Go, "r1", "f5"); ts.append({"off": off, "slope": b, "t": t, "n": n})
        b, t, n = slope_t(Go, "r5", "f5"); ts[-1].update({"r5_slope": b, "r5_t": t})
    out["offset_robust_h5"] = pd.DataFrame(ts)
    ts = []
    for off in range(0, 10, 2):
        Go = R[R.pos % 10 == off]
        b, t, n = slope_t(Go, "r5", "f10"); ts.append({"off": off, "r5_slope": b, "t": t, "n": n})
        b, t, n = slope_t(Go, "fc", "f10"); ts[-1].update({"fc_slope": b, "fc_t": t})
    out["offset_robust_h10"] = pd.DataFrame(ts)
    # forecast quintiles f10
    g = G10.dropna(subset=["fc", "f10"]).copy()
    g["q"] = pd.qcut(g["fc"].rank(method="first"), 5, labels=False)
    out["fc_q_f10"] = g.groupby("q").agg(fc=("fc", "mean"), r5=("r5", "mean"), f10=("f10", "mean"), n=("f10", "size"))
    return out
