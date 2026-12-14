def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    # trades
    T = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            if t is None or len(t) == 0: continue
            t = t.copy(); t["coin"] = coin; t["win"] = w; T.append(t)
    if T:
        T = pd.concat(T, ignore_index=True)
        T["dur_d"] = T["duration_minutes"] / 1440.0
        out["trades by coin"] = T.groupby("coin").agg(n=("net_profit_loss_percent", "size"),
            mean_net=("net_profit_loss_percent", "mean"), win_share=("net_profit_loss_percent", lambda x: (x > 0).mean()),
            mean_dur_d=("dur_d", "mean"))
        out["trades by side"] = T.groupby("side")["net_profit_loss_percent"].agg(["count", "mean", "median"])
        try:
            T["ef_bin"] = pd.qcut(T["entry_forecast"], 3, duplicates="drop").astype(str)
            out["trades by entry forecast third"] = T.groupby("ef_bin")["net_profit_loss_percent"].agg(["count", "mean"])
        except Exception as e:
            out["ef err"] = str(e)
    # in-regime bars: features at bar t vs next-day return, short-side, on days the book is in position vs not
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); r1 = c.pct_change()
            sd30 = r1.rolling(30, min_periods=20).std()
            hi30 = c.rolling(30, min_periods=20).max()
            df = pd.DataFrame({"coin": coin, "pos": np.arange(len(b)),
                "fa": (b.regime_trend == "falling") & (b.regime_agitation == "agitated"),
                "gap": (c / hi30 - 1) / sd30, "r1z": r1 / sd30,
                "r3z": (c / c.shift(3) - 1) / (sd30 * np.sqrt(3)),
                "f1": c.shift(-1) / c - 1, "f3": c.shift(-3) / c - 1,
                "inpos": b["postRebalance_current_allocation"].astype(float).abs() > 1e-6})
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    F = A[A.fa].dropna(subset=["f1"])
    out["regime bars, next day, by inpos"] = F.groupby("inpos")["f1"].agg(["count", "mean"])
    # gap bins over 3d nonoverlapping
    G = F[F.pos % 3 == 0].dropna(subset=["gap", "f3"]).copy()
    G["gbin"] = pd.cut(G["gap"], [-99, -4, -2, -1, 0.01])
    out["gap bins 3d"] = G.groupby("gbin", observed=True)["f3"].agg(["count", "mean", "std"])
    G["rbin"] = pd.qcut(G["r3z"], 4, duplicates="drop")
    out["3d move quartile -> next 3d"] = G.groupby("rbin", observed=True)["f3"].agg(["count", "mean", "std"])
    # share of rises
    out["share f3>0 in regime"] = float((G.f3 > 0).mean())
    return out
