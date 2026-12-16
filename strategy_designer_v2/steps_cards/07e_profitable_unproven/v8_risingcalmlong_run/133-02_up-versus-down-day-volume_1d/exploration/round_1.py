def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            b["r1"] = c.shift(-1) / c - 1
            for h in (1, 3, 5, 10, 20):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["p20"] = c / c.shift(20) - 1
            b["pos"] = b["postRebalance_current_allocation"].astype(float)
            b["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["raw"] = b.get("debug_info.components.updown_vol.last_history_value")
            b["coin"] = coin; b["win"] = w; b["i"] = np.arange(len(b))
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b[["timestamp","coin","win","i","year","close","r1","f1","f3","f5","f10","f20","p20","pos","rc","forecast","raw"]])
    B = pd.concat(rows, ignore_index=True)
    cm1 = B.groupby("coin")["r1"].mean()
    B["mkt"] = B["pos"] * B["coin"].map(cm1)
    B["contrib"] = B["pos"] * B["r1"]
    R = B[B["rc"] & B["r1"].notna()].copy()
    # book on regime days
    day = R.groupby("timestamp").agg(book=("contrib","mean"), mkt=("mkt","mean"), hold=("r1","mean"))
    out["book_regime_days"] = pd.Series({"days": len(day), "book_mean_bps": day.book.mean()*1e4,
        "market_part_bps": day.mkt.mean()*1e4, "timing_bps": (day.book-day.mkt).mean()*1e4,
        "hold_mean_bps": day.hold.mean()*1e4,
        "sharpe_book": day.book.mean()/day.book.std()*np.sqrt(365),
        "sharpe_hold": day.hold.mean()/day.hold.std()*np.sqrt(365),
        "timing_t": (day.book-day.mkt).mean()/((day.book-day.mkt).std()/np.sqrt(len(day)))})
    out["by_coin"] = R.groupby("coin").agg(coindays=("r1","size"), inpos=("pos", lambda x: (x>0).mean()),
        sum_contrib=("contrib","sum"), mkt_sum=("mkt","sum"), hold_mean_bps=("r1", lambda x: x.mean()*1e4))
    out["by_window"] = R.groupby("win").agg(coindays=("r1","size"), sum_contrib=("contrib","sum"), mkt_sum=("mkt","sum"), hold_sum=("r1","sum"))
    out["by_year"] = R.groupby("year").agg(coindays=("r1","size"), sum_contrib=("contrib","sum"), mkt_sum=("mkt","sum"), hold_sum=("r1","sum"))
    # in-regime: forecast>0 vs ==0, grid 5
    res = []
    for h in (1, 3, 5, 10, 20):
        G = B[(B["i"] % h == 0) & B["rc"] & B[f"f{h}"].notna() & B["forecast"].notna()].copy()
        cmh = B[(B["i"] % h == 0)].groupby("coin")[f"f{h}"].mean()
        G["ex"] = G[f"f{h}"] - G["coin"].map(cmh)
        on = G[G.forecast > 0]["ex"]; off = G[G.forecast <= 0]["ex"]
        sl = stats.linregress(G["forecast"], G["ex"])
        gr = G.dropna(subset=["raw"])
        slr = stats.linregress(gr["raw"].astype(float), gr["ex"]) if len(gr) > 30 else None
        tt = stats.ttest_ind(on, off, equal_var=False)
        allrc = G["ex"]
        res.append({"h": h, "n": len(G), "n_on": len(on), "ex_on_%": on.mean()*100, "ex_off_%": off.mean()*100,
                    "welch_t": tt.statistic, "ex_all_rc_%": allrc.mean()*100,
                    "t_all_rc": allrc.mean()/(allrc.std()/np.sqrt(len(allrc))),
                    "slope_fc_t": sl.slope/sl.stderr, "slope_raw_t": (slr.slope/slr.stderr) if slr else np.nan})
    out["horizons"] = pd.DataFrame(res)
    # quintiles of raw ratio in regime, 5d grid
    G = B[(B["i"] % 5 == 0) & B["rc"] & B["f5"].notna()].copy()
    cm5 = B[(B["i"] % 5 == 0)].groupby("coin")["f5"].mean()
    G["ex"] = G["f5"] - G["coin"].map(cm5)
    g2 = G.dropna(subset=["raw"]).copy()
    g2["q"] = pd.qcut(g2["raw"].astype(float), 5, labels=False)
    out["raw_quintiles_5d"] = g2.groupby("q").agg(n=("ex","size"), raw=("raw","mean"), ex_pct=("ex", lambda x: x.mean()*100), p20=("p20","mean"))
    g3 = G.dropna(subset=["p20"]).copy()
    g3["q"] = pd.qcut(g3["p20"], 5, labels=False)
    out["p20_quintiles_5d"] = g3.groupby("q").agg(n=("ex","size"), p20=("p20","mean"), ex_pct=("ex", lambda x: x.mean()*100), fc_pos=("forecast", lambda x: (x>0).mean()))
    # multivariate
    g4 = G.dropna(subset=["raw","p20"])
    X = np.column_stack([np.ones(len(g4)), g4["raw"].astype(float), g4["p20"]])
    y = g4["ex"].values
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    resid = y - X @ beta
    s2 = resid @ resid / (len(y) - 3)
    se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
    out["ols_raw_p20"] = pd.Series({"n": len(y), "t_raw": beta[1]/se[1], "t_p20": beta[2]/se[2], "corr_raw_p20": np.corrcoef(g4["raw"].astype(float), g4["p20"])[0,1]})
    # trades concentration
    T = pd.concat([t.assign(coin=c) for c, ws in data["trades"].items() for t in ws.values()], ignore_index=True)
    p = T["net_profit_loss_percent"].astype(float).sort_values(ascending=False)
    out["trades"] = pd.Series({"n": len(p), "sum": p.sum(), "top5_sum": p.head(5).sum(), "top10_sum": p.head(10).sum(),
        "win_share": (p>0).mean(), "median": p.median(), "mean_days": T["duration_minutes"].astype(float).mean()/1440})
    return out
