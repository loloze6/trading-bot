def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]; trades = data["trades"]
    rows = []
    for c in bars:
        for w, b in bars[c].items():
            b = b.reset_index(drop=True).copy()
            b["coin"] = c; b["win"] = w; b["pos"] = np.arange(len(b))
            b["r1"] = b["close"].shift(-1) / b["close"] - 1
            for h in (5, 10, 20):
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["past20"] = b["close"] / b["close"].shift(20) - 1
            b["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            # days into current rising calm run
            run = (b["rc"] != b["rc"].shift()).cumsum()
            b["age"] = b.groupby(run).cumcount()
            b["alloc"] = b["postRebalance_current_allocation"].fillna(0)
            b["gain"] = b["alloc"] * b["r1"]
            b["steady"] = b.get("debug_info.components.steadiness.last_history_value")
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    out = {}
    mu1 = B.groupby("coin")["r1"].mean()
    B["mkt"] = B["alloc"] * B["coin"].map(mu1)
    R = B[B["rc"] & B["r1"].notna()]
    out["n_regime_bars, in_pos share"] = f"{len(R)}, {(R.alloc>0).mean():.3f}"
    out["total gain sum / market part sum / timing"] = f"{R.gain.sum():.4f} / {R.mkt.sum():.4f} / {(R.gain-R.mkt).sum():.4f}"
    pc = R.groupby("coin").agg(days=("gain", "size"), inpos=("alloc", lambda x: (x > 0).sum()),
                                gain=("gain", "sum"), mkt=("mkt", "sum"), coin_mean_rc=("r1", "mean"))
    out["by coin"] = pc
    out["by window"] = R.groupby("win").agg(days=("gain", "size"), inpos=("alloc", lambda x: (x > 0).sum()), gain=("gain", "sum"), coin_r=("r1", "mean"))
    out["by year"] = R.groupby(R.timestamp.astype(str).str[:4]).agg(days=("gain","size"), gain=("gain","sum"), coin_r=("r1","mean"))
    # trades concentration
    T = pd.concat([t.assign(coin=c) for c in trades for w, t in trades[c].items() if len(t)], ignore_index=True)
    p = T["net_profit_loss_percent"].sort_values(ascending=False)
    out["trades n, sum, top5 sum, top10 sum, winshare"] = f"{len(p)}, {p.sum():.1f}, {p.head(5).sum():.1f}, {p.head(10).sum():.1f}, {(p>0).mean():.2f}"
    # rising calm grid analyses
    def grid(h):
        g = B[(B.pos % h == 0) & B.rc & B[f"f{h}"].notna()].copy()
        mu = B[(B.pos % h == 0) & B[f"f{h}"].notna()].groupby("coin")[f"f{h}"].mean()
        g["ex"] = g[f"f{h}"] - g.coin.map(mu)
        return g
    res = []
    for h in (5, 10, 20):
        g = grid(h)
        on = g[g.forecast > 0]; off = g[g.forecast <= 0]
        t = stats.ttest_ind(on.ex, off.ex, equal_var=False)
        res.append({"h": h, "n_on": len(on), "n_off": len(off), "tot_on": on[f"f{h}"].mean(), "tot_off": off[f"f{h}"].mean(),
                    "ex_on": on.ex.mean(), "ex_off": off.ex.mean(), "t_on_minus_off": t.statistic,
                    "ex_all_rc": g.ex.mean(), "t_ex_all": stats.ttest_1samp(g.ex, 0).statistic})
    out["rc grid: forecast on vs off"] = pd.DataFrame(res)
    g = grid(10)
    g["sq"] = pd.qcut(g["steady"].rank(method="first"), 4, labels=False) if g["steady"].notna().sum() > 20 else np.nan
    out["rc 10d by steadiness quartile"] = g.groupby("sq").agg(n=("ex", "size"), steady=("steady", "mean"), tot=("f10", "mean"), ex=("ex", "mean"))
    g["pq"] = pd.qcut(g["past20"].rank(method="first"), 4, labels=False)
    out["rc 10d by past20 quartile"] = g.groupby("pq").agg(n=("ex", "size"), past20=("past20", "mean"), tot=("f10", "mean"), ex=("ex", "mean"))
    g["aq"] = pd.cut(g["age"], [-1, 20, 40, 80, 2000])
    out["rc 10d by days into regime"] = g.groupby("aq").agg(n=("ex", "size"), tot=("f10", "mean"), ex=("ex", "mean"), fc_on=("forecast", lambda x: (x > 0).mean()))
    # daily gain by regime age and forecast
    R2 = R.copy(); R2["aq"] = pd.cut(R2["age"], [-1, 20, 40, 80, 2000])
    out["daily gain by regime age"] = R2.groupby("aq").agg(days=("gain","size"), inpos=("alloc", lambda x:(x>0).mean()), gain_sum=("gain","sum"), coin_r=("r1","mean"))
    return out
