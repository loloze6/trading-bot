def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    H = [1, 3, 5, 10, 20]
    drift = {}
    for coin, ws in bars.items():
        for h in H:
            vals = []
            for w, df in ws.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                vals += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(vals) if vals else np.nan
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
                "r1": r1, "z1": r1 / sw.shift(1),
                "r5": c.pct_change(5), "r10": c.pct_change(10), "r20": c.pct_change(20),
                "z5": c.pct_change(5) / (sw.shift(1) * np.sqrt(5)),
                "fc": df["forecast"], "day": pd.to_datetime(df["timestamp"]).dt.floor("D"),
            })
            for h in H:
                d[f"f{h}"] = c.shift(-h) / c - 1 - drift[(coin, h)]
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    R = A[A.rc]
    out = {}

    def slope_t(df, x, y):
        df = df[[x, y, "day"]].dropna()
        if len(df) < 20:
            return (np.nan, np.nan, len(df))
        X = df[x] - df[x].mean()
        b = (X * df[y]).sum() / (X ** 2).sum()
        e = df[y] - df[y].mean() - b * X
        g = (X * e).groupby(df["day"]).sum()
        se = np.sqrt((g ** 2).sum()) / (X ** 2).sum()
        return (b, b / se, len(df))

    tab = []
    for h in H:
        G = R[R.pos % h == 0]
        for x in ["r1", "z1", "r5", "z5", "r10", "r20"]:
            b, t, n = slope_t(G, x, f"f{h}")
            tab.append({"h": h, "x": x, "slope": b, "t": t, "n": n})
    out["slopes_rc_grid"] = pd.DataFrame(tab)

    tab = []
    for h in [5, 10]:
        G = A[(A.pos % h == 0)]
        for name, m in [("all", G.rc | ~G.rc), ("rc", G.rc), ("not_rc", ~G.rc)]:
            for x in ["z1", "r5"]:
                b, t, n = slope_t(G[m], x, f"f{h}")
                tab.append({"h": h, "set": name, "x": x, "slope": b, "t": t, "n": n})
    out["slopes_by_set"] = pd.DataFrame(tab)

    G = R[R.pos % 10 == 0].dropna(subset=["r5", "f10"]).copy()
    G["q"] = pd.qcut(G["r5"], 5, labels=False)
    out["r5_quintiles_f10"] = G.groupby("q").agg(r5=("r5", "mean"), f10=("f10", "mean"), n=("f10", "size"))
    G5 = R[R.pos % 5 == 0].dropna(subset=["z1", "f5"]).copy()
    G5["q"] = pd.qcut(G5["z1"], 5, labels=False)
    out["z1_quintiles_f5"] = G5.groupby("q").agg(z1=("z1", "mean"), f5=("f5", "mean"), n=("f5", "size"))
    out["by_coin_r5_f10"] = pd.DataFrame([dict(zip(["slope", "t", "n"], slope_t(g, "r5", "f10")), coin=k) for k, g in G.groupby("coin")])
    out["by_year_r5_f10"] = pd.DataFrame([dict(zip(["slope", "t", "n"], slope_t(g, "r5", "f10")), year=k) for k, g in G.groupby("year")])
    out["rc_mean_excess"] = pd.DataFrame({h: [R[R.pos % h == 0][f"f{h}"].mean(), R[R.pos % h == 0][f"f{h}"].count()] for h in H}, index=["mean", "n"])
    G["neg"] = G["r5"] < 0
    out["sign_r5_f10"] = G.groupby("neg")["f10"].agg(["mean", "count", "std"])
    return out
