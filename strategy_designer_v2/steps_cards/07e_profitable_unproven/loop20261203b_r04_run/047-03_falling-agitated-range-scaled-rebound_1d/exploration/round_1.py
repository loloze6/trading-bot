def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, ws in bars.items():
        for w, b in ws.items():
            b = b.copy().reset_index(drop=True)
            b["ts"] = pd.to_datetime(b["timestamp"])
            c = b["close"].astype(float)
            b["r_next"] = c.shift(-1) / c - 1
            b["ret_today"] = c / c.shift(1) - 1
            rng = (b["high"] - b["low"]).astype(float).rolling(30, min_periods=20).mean()
            b["z"] = (c - c.shift(1)) / rng
            tpv = b["total_portfolio_value"].astype(float)
            b["net_next"] = tpv.shift(-1) / tpv - 1
            b["alloc"] = b["postRebalance_current_allocation"].astype(float)
            b["fc"] = b["forecast"].astype(float)
            b["inreg"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            for h in (1, 3, 5, 10):
                b[f"f{h}"] = c.shift(-h) / c - 1
                b[f"g{h}"] = (np.arange(len(b)) % h == 0)
            b["coin"] = coin; b["win"] = w
            b["dow"] = b["ts"].dt.dayofweek
            b["year"] = b["ts"].dt.year
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    # coin mean daily & h returns over all windows (grid)
    mean_d = B.groupby("coin")["r_next"].mean()
    mean_h = {h: B[B[f"g{h}"]].groupby("coin")[f"f{h}"].mean() for h in (1, 3, 5, 10)}
    R = B[B["inreg"] & B["r_next"].notna()].copy()
    R["gross"] = R["alloc"] * R["r_next"]
    R["drift"] = R["alloc"] * R["coin"].map(mean_d)
    R["timing"] = R["gross"] - R["drift"]
    R["hold"] = R["r_next"]
    out = {}
    day = R.groupby("ts")[["net_next", "gross", "drift", "timing", "hold"]].mean()
    def sh(x): return x.mean() / x.std() * np.sqrt(365)
    out["book_daily"] = pd.DataFrame({"mean_bps": day.mean() * 1e4, "sharpe": day.apply(sh), "n_days": len(day)})
    bycoin = R.groupby("coin").agg(n=("net_next", "size"), net_sum=("net_next", "sum"), gross_sum=("gross", "sum"),
                                   drift_sum=("drift", "sum"), hold_mean_bps=("hold", lambda x: x.mean() * 1e4),
                                   mean_alloc=("alloc", "mean"))
    out["by_coin"] = bycoin
    out["by_year"] = R.groupby("year").agg(n=("net_next", "size"), net_sum=("net_next", "sum"),
                                           hold_sum=("hold", "sum"), mean_alloc=("alloc", "mean"))
    out["by_window"] = R.groupby("win").agg(n=("net_next", "size"), net_sum=("net_next", "sum"),
                                            hold_sum=("hold", "sum"), coins=("coin", "nunique"))
    # concentration: top days
    srt = day["net_next"].sort_values(ascending=False)
    out["top_days_share"] = pd.Series({"total_sum": srt.sum(), "top10_sum": srt.head(10).sum(),
                                       "top20_sum": srt.head(20).sum(), "bottom10_sum": srt.tail(10).sum()})
    # allocation quintile vs next return
    R["aq"] = pd.qcut(R["alloc"].rank(method="first"), 5, labels=False)
    out["by_alloc_q"] = R.groupby("aq").agg(alloc=("alloc", "mean"), n=("r_next", "size"),
                                            rnext_bps=("r_next", lambda x: x.mean() * 1e4),
                                            gross_bps=("gross", lambda x: x.mean() * 1e4))
    # scaled move of the day vs forward excess returns, grid per horizon
    res = []
    for h in (1, 3, 5, 10):
        G = B[B["inreg"] & B[f"g{h}"] & B[f"f{h}"].notna() & B["z"].notna()].copy()
        G["ex"] = G[f"f{h}"] - G["coin"].map(mean_h[h])
        G["zb"] = pd.cut(G["z"], [-99, -1, -0.5, -0.2, 0, 0.2, 0.5, 1, 99])
        for zb, g in G.groupby("zb", observed=True):
            t = g["ex"].mean() / (g["ex"].std() / np.sqrt(len(g))) if len(g) > 2 else np.nan
            res.append({"h": h, "zbin": str(zb), "n": len(g), "ex_pct": g["ex"].mean() * 100, "t": t})
        sl = stats.linregress(G["z"], G["ex"])
        res.append({"h": h, "zbin": "slope_on_z", "n": len(G), "ex_pct": sl.slope * 100, "t": sl.slope / sl.stderr})
    out["z_vs_fwd"] = pd.DataFrame(res)
    # day of week and previous-day sign of book gain
    out["by_dow"] = R.groupby("dow").agg(n=("gross", "size"), gross_bps=("gross", lambda x: x.mean() * 1e4),
                                         hold_bps=("hold", lambda x: x.mean() * 1e4))
    R["today_up"] = R["ret_today"] > 0
    out["by_today_sign"] = R.groupby("today_up").agg(n=("gross", "size"), gross_bps=("gross", lambda x: x.mean() * 1e4),
                                                     hold_bps=("hold", lambda x: x.mean() * 1e4), alloc=("alloc", "mean"),
                                                     fc=("fc", "mean"))
    return out
