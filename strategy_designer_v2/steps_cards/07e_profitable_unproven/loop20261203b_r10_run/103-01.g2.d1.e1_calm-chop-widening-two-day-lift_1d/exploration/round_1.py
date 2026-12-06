def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    # --- book on regime days ---
    rows = []
    for c, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.copy()
            b["ts"] = pd.to_datetime(b["timestamp"])
            b["day"] = b["ts"].dt.floor("D")
            g = b.groupby("day").last()
            g["pv"] = g["postRebalance_total_value"]
            g["bret"] = g["pv"].pct_change()
            g["cret"] = g["close"].pct_change()
            g["inreg_prev"] = ((g["regime_trend"] == "choppy") & (g["regime_agitation"] == "calm")).shift(1)
            g["alloc_prev"] = g["postRebalance_current_allocation"].shift(1)
            g["coin"] = c; g["win"] = w; g["year"] = g.index.year
            rows.append(g.reset_index())
    D = pd.concat(rows)
    R = D[D["inreg_prev"] == True].dropna(subset=["bret", "cret"])
    # coin mean daily return over all windows (all days)
    cm = D.groupby("coin")["cret"].mean()
    R = R.assign(drift=R["coin"].map(cm) * R["alloc_prev"].fillna(0))
    daily = R.groupby("day").agg(b=("bret", "mean"), h=("cret", "mean"), d=("drift", "mean"))
    out["book_regime_days"] = pd.Series({
        "days": len(daily), "mean_bps": daily.b.mean() * 1e4, "sharpe": daily.b.mean() / daily.b.std() * np.sqrt(365),
        "hold_mean_bps": daily.h.mean() * 1e4, "drift_part_bps": daily.d.mean() * 1e4,
        "t_book": daily.b.mean() / (daily.b.std() / np.sqrt(len(daily)))})
    def agg(gr):
        return pd.Series({"coin_days": len(gr), "book_mean_bps": gr.bret.mean() * 1e4, "book_sum_pct": gr.bret.sum() * 100,
                          "coin_mean_bps": gr.cret.mean() * 1e4, "held_share": (gr.alloc_prev.abs() > 0).mean(),
                          "mean_alloc": gr.alloc_prev.mean()})
    out["by_coin"] = R.groupby("coin").apply(agg)
    out["by_window"] = R.groupby("win").apply(agg)
    out["by_year"] = R.groupby("year").apply(agg)
    # trades
    T = []
    for c, ws in data["trades"].items():
        for w, t in ws.items():
            t = t.copy(); t["coin"] = c; t["win"] = w; T.append(t)
    T = pd.concat(T)
    p = T["net_profit_loss_percent"].sort_values(ascending=False)
    out["trades"] = pd.Series({"n": len(p), "sum": p.sum(), "top5_sum": p.head(5).sum(), "top10_sum": p.head(10).sum(),
                               "win_rate": (p > 0).mean(), "median": p.median(), "mean_dur_days": T.duration_minutes.mean() / 1440})
    # --- horizons: in-regime grid, forecast>0 vs 0, by horizon ---
    hz = []
    for h in [1, 2, 3, 5, 10]:
        cells = []
        for c, ws in data["bars"].items():
            allr = []
            for w, b in ws.items():
                cl = b["close"].values
                idx = np.arange(0, len(b) - h, h)
                allr += list(cl[idx + h] / cl[idx] - 1)
            mu = np.mean(allr) if allr else np.nan
            for w, b in ws.items():
                b = b.reset_index(drop=True)
                cl = b["close"].values
                rng = (b["high"] - b["low"]) / b["close"]
                ratio = rng.rolling(3).mean() / rng.rolling(20).mean() - 1
                dret = b["close"].pct_change()
                for i in range(0, len(b) - h, h):
                    if b.regime_trend[i] == "choppy" and b.regime_agitation[i] == "calm":
                        cells.append((c, cl[i + h] / cl[i] - 1 - mu, cl[i + h] / cl[i] - 1, b.forecast[i], ratio[i], rng[i] / rng.rolling(20).mean()[i], dret[i]))
        X = pd.DataFrame(cells, columns=["coin", "ex", "tot", "f", "ratio", "r1", "dret"]).dropna()
        pos = X[X.f > 0]; zero = X[X.f == 0]
        s = stats.linregress(X.ratio, X.ex)
        s1 = stats.linregress(X.r1, X.ex)
        hz.append(pd.Series({"h": h, "n": len(X), "ex_pos_pct": pos.ex.mean() * 100, "ex_zero_pct": zero.ex.mean() * 100,
                             "t_pos_minus_zero": stats.ttest_ind(pos.ex, zero.ex, equal_var=False).statistic,
                             "tot_pos_pct": pos.tot.mean() * 100, "slope_t_ratio3": s.slope / s.stderr,
                             "slope_t_range1day": s1.slope / s1.stderr,
                             "ex_downday_wide": X[(X.r1 > 1.3) & (X.dret < 0)].ex.mean() * 100,
                             "ex_upday_wide": X[(X.r1 > 1.3) & (X.dret > 0)].ex.mean() * 100,
                             "t_dret": stats.linregress(X.dret, X.ex).slope / stats.linregress(X.dret, X.ex).stderr}))
        if h == 2:
            X["q"] = pd.qcut(X.ratio, 5, labels=False)
            out["h2_ratio_quintiles"] = X.groupby("q").agg(n=("ex", "size"), ex_pct=("ex", lambda v: v.mean() * 100), ratio=("ratio", "mean"))
            X["qd"] = pd.qcut(X.dret, 5, labels=False)
            out["h2_dayret_quintiles"] = X.groupby("qd").agg(n=("ex", "size"), ex_pct=("ex", lambda v: v.mean() * 100), dret=("dret", "mean"))
            out["h2_by_coin_pos"] = X[X.f > 0].groupby("coin").agg(n=("ex", "size"), ex_pct=("ex", lambda v: v.mean() * 100))
    out["horizons"] = pd.DataFrame(hz)
    return out
