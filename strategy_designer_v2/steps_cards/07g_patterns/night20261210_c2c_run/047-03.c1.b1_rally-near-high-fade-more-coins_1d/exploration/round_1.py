def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            d = pd.DataFrame({
                "coin": coin, "win": w,
                "ts": pd.to_datetime(b["timestamp"]),
                "r1": c / c.shift(1) - 1,
                "r3p": c / c.shift(3) - 1,
                "r7p": c / c.shift(7) - 1,
                "f1": c.shift(-1) / c - 1,
                "f3": c.shift(-3) / c - 1,
                "prox": c / c.rolling(30, min_periods=20).max() - 1,
                "dlow": c / c.rolling(30, min_periods=20).min() - 1,
                "rng": (b["high"] - b["low"]) / c,
                "clv": (b["close"] - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan),
                "vol20": (c / c.shift(1) - 1).rolling(20, min_periods=10).std(),
                "fa": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
                "pos": b["postRebalance_current_allocation"].astype(float),
                "grid3": (np.arange(len(b)) % 3) == 0,
            })
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    # drift per coin over all windows (non-overlapping)
    d1 = A.groupby("coin")["f1"].mean()
    d3 = A[A.grid3].groupby("coin")["f3"].mean()
    A["x1"] = A["f1"] - A["coin"].map(d1)
    A["x3"] = A["f3"] - A["coin"].map(d3)
    F = A[A.fa].copy()
    F["z1"] = F["r1"] / F["vol20"]
    out = {}
    out["n_fa_bars_by_coin"] = F.groupby("coin").size()

    def tab(df, col, y, q=5):
        df = df.dropna(subset=[col, y])
        g = pd.qcut(df[col], q, labels=False, duplicates="drop")
        r = df.groupby(g)[y].agg(["count", "mean"])
        r["t"] = df.groupby(g)[y].apply(lambda s: s.mean() / (s.std() / np.sqrt(len(s))))
        r["xmean"] = df.groupby(g)[col].mean()
        return r
    out["next1_by_z1_quintile"] = tab(F, "z1", "x1")
    G = F[F.grid3]
    out["next3_by_r1_quint_grid"] = tab(G, "r1", "x3")
    out["next3_by_prox_quint_grid"] = tab(G, "prox", "x3")
    out["next3_by_dlow_quint_grid"] = tab(G, "dlow", "x3")
    out["next3_by_r7_quint_grid"] = tab(G, "r7p", "x3")
    out["next3_by_rng_quint_grid"] = tab(G, "rng", "x3")
    out["next3_by_clv_quint_grid"] = tab(G, "clv", "x3")
    out["next3_by_vol20_quint_grid"] = tab(G, "vol20", "x3")
    out["next1_by_weekday"] = F.groupby(F.ts.dt.dayofweek)["x1"].agg(["count", "mean", lambda s: s.mean()/(s.std()/np.sqrt(len(s)))])
    out["next1_by_year"] = F.groupby(F.ts.dt.year)["x1"].agg(["count", "mean"])
    # up days only: prox vs next3
    U = G[G.r1 > 0]
    out["updays_next3_by_prox_tercile"] = tab(U, "prox", "x3", 3)
    out["updays_next3_by_r1_tercile"] = tab(U, "r1", "x3", 3)
    # book position effect
    P = F.dropna(subset=["f1"])
    P = P[P.pos != 0]
    out["book_pos_bar_gain_mean_bps"] = float((P.pos * P.f1).mean() * 1e4)
    out["book_gain_by_coin_bps"] = P.assign(g=P.pos * P.f1).groupby("coin")["g"].agg(["count", "mean"]) * [1, 1e4]
    return out
