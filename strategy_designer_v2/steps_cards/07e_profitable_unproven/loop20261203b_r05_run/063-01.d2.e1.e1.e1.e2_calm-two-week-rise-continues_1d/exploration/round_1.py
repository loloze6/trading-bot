def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]; days = data["days"]
    rows = []
    for coin in bars:
        for w, b in bars[coin].items():
            b = b.copy().reset_index(drop=True)
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["pos"] = b["postRebalance_current_allocation"].fillna(0)
            b["r1"] = b["close"].shift(-1) / b["close"] - 1
            v = b["postRebalance_total_value"]
            b["bookr"] = v.shift(-1) / v - 1  # approx book return next day
            b["coin"] = coin; b["w"] = w; b["i"] = np.arange(len(b))
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            for h in [1, 3, 5, 10, 20]:
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    # drift per coin over all windows, per horizon (non-overlapping grid)
    drift = {}
    for h in [1, 3, 5, 10, 20]:
        g = B[(B["i"] % h == 0)]
        drift[h] = g.groupby("coin")[f"f{h}"].mean()
    R = B[B["inreg"]].copy()
    # book on regime days
    R["mkt"] = R["pos"] * R["coin"].map(drift[1])
    daily = R.dropna(subset=["bookr", "r1"]).groupby(["w", "timestamp"]).agg(
        book=("bookr", "mean"), hold=("r1", "mean"), mkt=("mkt", "mean"))
    s = lambda x: x.mean() / x.std() * np.sqrt(365)
    out["book_summary"] = pd.Series({
        "days": len(daily), "book_mean_bps": daily.book.mean()*1e4,
        "market_part_bps": daily.mkt.mean()*1e4,
        "timing_bps": (daily.book.mean()-daily.mkt.mean())*1e4,
        "hold_mean_bps": daily.hold.mean()*1e4,
        "book_sharpe": s(daily.book), "hold_sharpe": s(daily.hold),
        "share_days_in_pos": (R["pos"].abs() > 0).mean()})
    # per coin
    R["contrib"] = R["bookr"]
    pc = R.groupby("coin").agg(days=("bookr", "size"), book_bps=("bookr", lambda x: x.mean()*1e4),
                               r1_bps=("r1", lambda x: x.mean()*1e4), possh=("pos", lambda x: (x.abs()>0).mean()))
    pc["drift1_bps"] = pc.index.map(drift[1]) * 1e4
    pc["sum_book"] = R.groupby("coin")["bookr"].sum()
    out["per_coin"] = pc
    out["per_window"] = R.groupby("w").agg(days=("bookr","size"), sum_book=("bookr","sum"),
                                            mean_r1_bps=("r1", lambda x: x.mean()*1e4))
    out["per_year"] = R.groupby("year").agg(days=("bookr","size"), sum_book=("bookr","sum"),
                                             mean_r1_bps=("r1", lambda x: x.mean()*1e4))
    # held vs not held days in regime
    R["held"] = R["pos"] > 0
    out["held_vs_flat_r1"] = R.groupby("held")["r1"].agg(["size", "mean", "std"])
    # regime excess: forward returns in regime vs drift, and by forecast group
    res = []
    for h in [1, 3, 5, 10, 20]:
        g = R[(R["i"] % h == 0)].dropna(subset=[f"f{h}"]).copy()
        g["ex"] = g[f"f{h}"] - g["coin"].map(drift[h])
        g["fgrp"] = np.where(g["forecast"] <= 0, "f0",
                     np.where(g["forecast"] < g.loc[g.forecast>0,"forecast"].median(), "lowpos", "highpos"))
        for k, gg in [("all", g)] + list(g.groupby("fgrp")):
            dd = gg.groupby(["w","timestamp"])["ex"].sum()
            t = dd.mean()/ (dd.std()/np.sqrt(len(dd))) if len(dd) > 2 else np.nan
            res.append({"h": h, "grp": k, "n": len(gg), "mean_ex_%": gg["ex"].mean()*100,
                        "mean_tot_%": gg[f"f{h}"].mean()*100, "t_ex_day": t})
    out["fwd_excess_by_group"] = pd.DataFrame(res)
    # regime drift vs out-of-regime per coin, 5d grid
    g5 = B[(B["i"] % 5 == 0)].dropna(subset=["f5"])
    out["f5_in_vs_out"] = g5.groupby(["coin","inreg"])["f5"].mean().unstack()*100
    # trades concentration
    tr = []
    for coin in data["trades"]:
        for w, t in data["trades"][coin].items():
            t = t.copy(); t["coin"] = coin; tr.append(t)
    T = pd.concat(tr, ignore_index=True)
    p = T["net_profit_loss_percent"].sort_values(ascending=False)
    out["trades"] = pd.Series({"n": len(T), "sum": p.sum(), "top5_sum": p.head(5).sum(),
                               "top10_sum": p.head(10).sum(), "winrate": (p>0).mean(),
                               "mean_dur_days": T["duration_minutes"].mean()/1440})
    return out
