def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]
            b["coin"] = coin; b["win"] = w
            b["inreg"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            b["alloc"] = b["postRebalance_current_allocation"].fillna(0)
            b["ret1"] = c.shift(-1) / c - 1
            b["bookr"] = b["postRebalance_total_value"].shift(-1) / b["postRebalance_total_value"] - 1
            b["fwd5"] = c.shift(-5) / c - 1
            rng = (b["high"] - b["low"]) / c
            b["width"] = (b["high"] - b["low"]) / (b["high"] - b["low"]).rolling(20, min_periods=20).mean() - 1
            b["dayret"] = c / c.shift(1) - 1
            b["clv"] = (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
            b["r20"] = c / c.shift(20) - 1
            b["r5p"] = c / c.shift(5) - 1
            b["pos"] = np.arange(len(b))
            b["grid"] = (b["pos"] % 5 == 0)
            # distance from 20-day high
            b["dd20"] = c / c.rolling(20, min_periods=20).max() - 1
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    # drift per coin over all windows (5-bar grid)
    g = B[B["grid"]]
    drift = g.groupby("coin")["fwd5"].mean()
    B["ex5"] = B["fwd5"] - B["coin"].map(drift)
    R = B[B["inreg"]].copy()
    # book daily on regime days: mean over coins
    day = R.dropna(subset=["bookr"]).groupby(["win", "timestamp"]).agg(book=("bookr", "mean"), hold=("ret1", "mean"), n=("coin", "size")).reset_index().sort_values(["win", "timestamp"], key=lambda s: s.map(lambda x: int(x[1:])) if s.name == "win" else s)
    day = day.sort_values(["timestamp"])
    v = (1 + day["book"]).cumprod()
    dd = v / v.cummax() - 1
    day["dd"] = dd.values
    out["book overall"] = pd.Series({"days": len(day), "mean bps": day["book"].mean()*1e4, "sd%": day["book"].std()*100,
                                     "maxDD%": dd.min()*100, "total%": (v.iloc[-1]-1)*100, "hold mean bps": day["hold"].mean()*1e4})
    out["book by window"] = day.groupby("win").agg(days=("book", "size"), book_bps=("book", lambda x: x.mean()*1e4),
                                                   book_sum=("book", lambda x: (np.prod(1+x)-1)*100), hold_sum=("hold", lambda x: (np.prod(1+x)-1)*100),
                                                   worst_dd=("dd", "min"))
    # deepest fall period: from peak to trough
    i_tr = int(np.argmin(dd.values)); i_pk = int(np.argmax(v.values[:i_tr+1]))
    seg = day.iloc[i_pk:i_tr+1]
    out["deepest fall"] = pd.Series({"days": len(seg), "wins": ",".join(sorted(seg["win"].unique())), "book_chain%": (np.prod(1+seg["book"])-1)*100, "hold_chain%": (np.prod(1+seg["hold"])-1)*100})
    # coin-level contributions in regime
    out["by coin"] = R.groupby("coin").agg(days=("bookr", "size"), inpos=("alloc", lambda x: (x > 0).mean()), mean_alloc=("alloc", "mean"),
                                           book_bps=("bookr", lambda x: x.mean()*1e4), hold_bps=("ret1", lambda x: x.mean()*1e4))
    # width quintiles on regime grid
    G = R[R["grid"]].dropna(subset=["ex5", "width"]).copy()
    G["wq"] = pd.qcut(G["width"], 5, labels=False)
    out["width quintile"] = G.groupby("wq").agg(n=("ex5", "size"), wmean=("width", "mean"), ex5=("ex5", lambda x: x.mean()*100), fwd5=("fwd5", lambda x: x.mean()*100), t=("ex5", lambda x: stats.ttest_1samp(x, 0).statistic))
    # width x day direction
    G["up"] = G["dayret"] > 0
    G["wide"] = G["width"] > 0
    out["wide x dayup"] = G.groupby(["wide", "up"]).agg(n=("ex5", "size"), ex5=("ex5", lambda x: x.mean()*100), t=("ex5", lambda x: stats.ttest_1samp(x, 0).statistic))
    # wide days by clv tercile and by r20 tercile
    W = G[G["wide"]].copy(); N = G[~G["wide"]].copy()
    for nm, col in [("clv", "clv"), ("r20", "r20"), ("dd20", "dd20"), ("r5p", "r5p")]:
        edges = G[col].quantile([1/3, 2/3]).values
        G[nm+"t"] = np.digitize(G[col], edges)
        out[f"{nm} tercile x wide"] = G.groupby([nm+"t", "wide"]).agg(n=("ex5", "size"), ex5=("ex5", lambda x: x.mean()*100), t=("ex5", lambda x: stats.ttest_1samp(x, 0).statistic if len(x) > 2 else np.nan))
    # longer horizons on wide vs narrow
    for h in [1, 3, 10, 20]:
        B[f"f{h}"] = B.groupby(["coin", "win"])["close"].transform(lambda s: s.shift(-h) / s - 1)
    R2 = B[B["inreg"]].dropna(subset=["width"])
    hz = {}
    for h in [1, 3, 5, 10, 20]:
        col = "fwd5" if h == 5 else f"f{h}"
        gg = R2[(R2["pos"] % h == 0)].dropna(subset=[col])
        hz[h] = {"wide_mean%": gg.loc[gg.width > 0.5, col].mean()*100, "n_w": (gg.width > 0.5).sum(), "narrow_mean%": gg.loc[gg.width < -0.3, col].mean()*100, "all%": gg[col].mean()*100}
    out["horizons"] = pd.DataFrame(hz).T
    # trades
    T = pd.concat([t.assign(coin=c) for c, ws in data["trades"].items() for w, t in ws.items()], ignore_index=True)
    out["trades"] = pd.Series({"n": len(T), "mean gross%": T["profit_loss_percent"].mean(), "mean net%": T["net_profit_loss_percent"].mean(), "median dur d": T["duration_minutes"].median()/1440, "win share": (T["net_profit_loss_percent"] > 0).mean()})
    # year
    out["book by year"] = R.groupby("year").agg(days=("bookr", "size"), book_bps=("bookr", lambda x: x.mean()*1e4), hold_bps=("ret1", lambda x: x.mean()*1e4))
    return out
