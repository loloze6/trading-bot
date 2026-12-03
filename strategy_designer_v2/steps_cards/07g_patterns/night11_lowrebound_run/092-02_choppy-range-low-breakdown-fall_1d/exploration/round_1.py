def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            v = b["volume"].astype(float)
            r1 = c.pct_change()
            fwd = c.shift(-H) / c - 1
            low30 = c.rolling(30, min_periods=30).min()
            high30 = c.rolling(30, min_periods=30).max()
            d = pd.DataFrame({
                "coin": coin, "win": w,
                "pos": np.arange(len(b)),
                "fwd": fwd,
                "dist_low": c / low30 - 1,
                "dist_high": c / high30 - 1,
                "ret30": c / c.shift(30) - 1,
                "ret60": c / c.shift(60) - 1,
                "ret1": r1,
                "ret5": c / c.shift(5) - 1,
                "vol10": r1.rolling(10).std(),
                "vol60": r1.rolling(60, min_periods=30).std(),
                "relvol": v / v.rolling(30, min_periods=20).mean(),
                "range": (b["high"] - b["low"]) / c,
                "clpos": (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "fc": b["forecast"].astype(float),
                "alloc": b["postRebalance_current_allocation"].astype(float),
            })
            d["vratio"] = d["vol10"] / d["vol60"]
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    G = A[(A["pos"] % H == 0) & A["fwd"].notna()].copy()
    cm = G.groupby("coin")["fwd"].mean()
    G["ex"] = G["fwd"] - G["coin"].map(cm)
    sd = G.groupby("coin")["fwd"].std()
    G["z"] = G["ex"] / G["coin"].map(sd)
    out = {}
    def grp(df, key, q=5):
        x = df[[key, "ex", "z"]].dropna()
        if len(x) < 50: return "too few"
        x["b"] = pd.qcut(x[key].rank(method="first"), q, labels=False)
        g = x.groupby("b").agg(lo=(key, "min"), hi=(key, "max"), n=("ex", "size"),
                               mean_ex=("ex", "mean"), mean_z=("z", "mean"),
                               t=("ex", lambda s: s.mean() / (s.std() / np.sqrt(len(s)))))
        return g.round(4)
    for k in ["dist_low", "dist_high", "ret30", "ret60", "ret1", "ret5", "vratio", "relvol", "range", "clpos"]:
        out["all_" + k] = grp(G, k)
    ch = G[G["ret60"].abs() <= 0.10]
    out["choppy_n"] = len(ch)
    for k in ["dist_low", "ret5", "ret1", "relvol", "vratio", "ret30"]:
        out["choppy_" + k] = grp(ch, k)
    fa = G[G["ret60"] < -0.10]
    out["falling_dist_low"] = grp(fa, "dist_low")
    out["falling_ret5"] = grp(fa, "ret5")
    ri = G[G["ret60"] > 0.10]
    out["rising_dist_low"] = grp(ri, "dist_low")
    out["rising_ret5"] = grp(ri, "ret5")
    out["weekday"] = G.groupby("wd")["ex"].agg(["size", "mean", lambda s: s.mean()/(s.std()/np.sqrt(len(s)))]).round(4)
    out["year"] = G.groupby("year")["ex"].agg(["size", "mean"]).round(4)
    out["coin"] = G.groupby("coin")["ex"].agg(["size", "mean"]).round(4)
    # book
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            x = d[["book_return", "coin_return"]].copy(); x["coin"] = coin; x["win"] = w
            dd.append(x)
    D = pd.concat(dd).dropna()
    out["book_by_win"] = D.groupby("win")[["book_return", "coin_return"]].mean().round(5)
    tr = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            if len(t): tt = t.copy(); tt["coin"] = coin; tr.append(tt)
    if tr:
        T = pd.concat(tr)
        T["efq"] = pd.qcut(T["entry_forecast"].rank(method="first"), 4, labels=False)
        out["trades_by_entry_fc"] = T.groupby("efq").agg(n=("net_profit_loss_percent", "size"),
            fc=("entry_forecast", "mean"), net=("net_profit_loss_percent", "mean"),
            win=("net_profit_loss_percent", lambda s: (s > 0).mean())).round(3)
    return out
