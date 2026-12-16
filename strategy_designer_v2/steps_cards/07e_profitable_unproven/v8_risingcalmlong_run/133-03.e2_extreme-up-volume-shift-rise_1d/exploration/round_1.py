def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); v = b["volume"].astype(float)
            b["coin"] = coin; b["win"] = w
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["reg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["pos"] = b["postRebalance_current_allocation"].astype(float)
            b["r1"] = c.shift(-1) / c - 1
            for h in (1, 3, 5, 10, 20):
                b[f"f{h}"] = c.shift(-h) / c - 1
            up = (c > c.shift(1)).astype(float)
            b["upshare10"] = (v * up).rolling(10).sum() / v.rolling(10).sum()
            b["ret10"] = c / c.shift(10) - 1
            b["ret20"] = c / c.shift(20) - 1
            b["grid5"] = (np.arange(len(b)) % 5) == 0
            b["fc"] = b["forecast"].astype(float)
            b["raw"] = b.get("debug_info.components.upvol_shift.last_history_value", np.nan)
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    # coin drifts (daily and 5-bar grid)
    d1 = B.groupby("coin")["r1"].mean()
    B["drift1"] = B["coin"].map(d1)
    for h in (1, 3, 5, 10, 20):
        g = B[(np.arange(len(B)) >= 0)]
    dh = {}
    for h in (1, 3, 5, 10, 20):
        m = {}
        for coin, wins in data["bars"].items():
            vals = []
            for w, b in wins.items():
                c = b["close"].astype(float).values
                idx = np.arange(0, len(c) - h, h)
                vals += list(c[idx + h] / c[idx] - 1)
            m[coin] = np.mean(vals)
        dh[h] = m
        B[f"x{h}"] = B[f"f{h}"] - B["coin"].map(m)
    R = B[B["reg"] & B["r1"].notna()].copy()
    R["contrib"] = R["pos"] * R["r1"]
    R["drift_part"] = R["pos"] * R["drift1"]
    R["hold"] = R["r1"]
    day = R.groupby("timestamp").agg(book=("contrib", "mean"), drift=("drift_part", "mean"),
                                     hold=("hold", "mean"), n=("coin", "size"))
    out["book_days"] = pd.Series({"days": len(day), "book_mean_bps": day.book.mean()*1e4,
        "drift_part_bps": day.drift.mean()*1e4, "timing_bps": (day.book-day.drift).mean()*1e4,
        "hold_mean_bps": day.hold.mean()*1e4, "book_sharpe": day.book.mean()/day.book.std()*np.sqrt(365),
        "hold_sharpe": day.hold.mean()/day.hold.std()*np.sqrt(365),
        "share_in_pos": (R.pos != 0).mean(), "mean_pos_when_in": R.pos[R.pos != 0].mean()})
    out["by_coin"] = R.groupby("coin").agg(days=("contrib", "size"), contrib_sum=("contrib", "sum"),
        drift_sum=("drift_part", "sum"), in_pos=("pos", lambda s: (s != 0).mean()), hold_mean_bps=("r1", lambda s: s.mean()*1e4))
    out["by_window"] = R.groupby("win").agg(days=("contrib", "size"), contrib_sum=("contrib", "sum"),
        drift_sum=("drift_part", "sum"), hold_mean_bps=("r1", lambda s: s.mean()*1e4), in_pos=("pos", lambda s: (s != 0).mean()))
    # in position vs out: next-day return of the coin
    R["inpos"] = R.pos > 0
    out["next1_in_vs_out_bps"] = R.groupby("inpos")["x1"].agg(["count", "mean", "std"]).assign(mean=lambda d: d["mean"]*1e4)
    # forecast buckets on grid, several horizons
    G = R[R.grid5].copy()
    pos = G.fc > 0
    G["bucket"] = "zero"
    G.loc[pos, "bucket"] = pd.qcut(G.loc[pos, "fc"].rank(method="first"), 4, labels=["q1", "q2", "q3", "q4"]).astype(str)
    tab = {}
    for h in (1, 3, 5, 10, 20):
        tab[f"x{h}_%"] = G.groupby("bucket")[f"x{h}"].mean()*100
    tab["n"] = G.groupby("bucket").size()
    out["fc_bucket_excess"] = pd.DataFrame(tab)
    # raw shift quintiles (recorded), and up-share level, and ret10 control
    for col in ("raw", "upshare10", "ret10", "ret20"):
        g = G[G[col].notna()].copy()
        g["q"] = pd.qcut(g[col].rank(method="first"), 5, labels=False)
        out[f"{col}_quint"] = g.groupby("q").agg(n=("x5", "size"), x5_pct=("x5", lambda s: s.mean()*100),
                                                 x10_pct=("x10", lambda s: s.mean()*100), x20_pct=("x20", lambda s: s.mean()*100),
                                                 mean_val=(col, "mean"))
    # correlations on grid
    cc = {}
    for col in ("raw", "upshare10", "ret10", "ret20"):
        g = G[[col, "x5", "x10"]].dropna()
        cc[col] = pd.Series({"spear_x5": stats.spearmanr(g[col], g["x5"])[0], "spear_x10": stats.spearmanr(g[col], g["x10"])[0], "n": len(g)})
    out["spearman"] = pd.DataFrame(cc).T
    # trades concentration
    T = pd.concat([t.assign(coin=c) for c, ws in data["trades"].items() for w, t in ws.items() if len(t)], ignore_index=True)
    p = T["net_profit_loss_percent"].astype(float).sort_values(ascending=False)
    out["trades"] = pd.Series({"n": len(p), "sum": p.sum(), "top5_sum": p.head(5).sum(), "top10_sum": p.head(10).sum(),
                               "win_rate": (p > 0).mean(), "mean": p.mean(), "median": p.median()})
    return out
