def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        # coin mean daily return over all windows
        allr = []
        for w, b in wins.items():
            allr.append(b["close"].pct_change().dropna())
        mu = pd.concat(allr).mean() if allr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            b["ret1"] = b["close"].shift(-1) / b["close"] - 1
            b["pos"] = b["postRebalance_current_allocation"].fillna(0)
            b["bookret_next"] = b["postRebalance_total_value"].shift(-1)
            # book daily return: value at next bar's postRebalance / this bar's postRebalance -1
            b["book1"] = b["postRebalance_total_value"].shift(-1) / b["postRebalance_total_value"] - 1
            for h in [1, 3, 5, 10, 20]:
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            r = b["close"].pct_change()
            b["sr"] = (b["close"] / b["close"].shift(5) - 1) / (r.rolling(20).std() * np.sqrt(5))
            b["vr"] = b["volume"] / b["volume"].rolling(30).median().shift(1)
            b["r1"] = r
            b["d200"] = b["close"] / b["close"].rolling(min(len(b), 100), min_periods=50).mean() - 1
            b["coin"] = coin; b["win"] = w; b["mu"] = mu
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["idx"] = np.arange(len(b))
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    R = B[B["regime_trend"] == "rising"].dropna(subset=["book1"]).copy()
    R["mkt"] = R["pos"] * R["mu"]
    R["timing"] = R["book1"] - R["mkt"]
    out["book_split_rising"] = pd.Series({"n_coindays": len(R), "book_mean_bps": R["book1"].mean()*1e4,
        "market_part_bps": R["mkt"].mean()*1e4, "timing_bps": R["timing"].mean()*1e4,
        "timing_t": R["timing"].mean()/R["timing"].std()*np.sqrt(len(R)), "mean_pos": R["pos"].mean(),
        "hold_mean_bps": R["ret1"].mean()*1e4})
    out["by_coin"] = R.groupby("coin").agg(n=("book1","size"), book_bps=("book1", lambda x: x.mean()*1e4),
        sum_book=("book1","sum"), timing_bps=("timing", lambda x: x.mean()*1e4), hold_bps=("ret1", lambda x: x.mean()*1e4))
    out["by_year"] = R.groupby("year").agg(n=("book1","size"), book_bps=("book1", lambda x: x.mean()*1e4),
        sum_book=("book1","sum"), hold_bps=("ret1", lambda x: x.mean()*1e4))
    out["by_agitation"] = R.groupby("regime_agitation").agg(n=("book1","size"), book_bps=("book1", lambda x: x.mean()*1e4),
        timing_bps=("timing", lambda x: x.mean()*1e4), hold_bps=("ret1", lambda x: x.mean()*1e4), pos=("pos","mean"))
    # in position vs flat, next-day coin return in rising
    R["inpos"] = R["pos"] > 0
    out["inpos_vs_flat"] = R.groupby("inpos").agg(n=("ret1","size"), coin_next_bps=("ret1", lambda x: x.mean()*1e4),
        sr_mean=("sr","mean"))
    # graded effect across horizons, non-overlapping grid, rising, sr>0, sr quintiles
    res = []
    for h in [1, 3, 5, 10, 20]:
        g = B[(B["idx"] % h == 0) & (B["regime_trend"] == "rising")].dropna(subset=[f"f{h}", "sr"])
        # drift per coin over h: mean of non-overlapping h-returns over all windows
        drift = B[B["idx"] % h == 0].groupby("coin")[f"f{h}"].mean()
        g = g.assign(ex=g[f"f{h}"] - g["coin"].map(drift))
        sl = stats.linregress(g["sr"], g["ex"])
        pos = g[g["sr"] > 0]; neg = g[g["sr"] <= 0]
        res.append({"h": h, "n": len(g), "slope_t_all": sl.slope / sl.stderr, "ex_sr_pos_pct": pos["ex"].mean()*100,
                    "ex_sr_neg_pct": neg["ex"].mean()*100,
                    "welch_t_pos_minus_neg": stats.ttest_ind(pos["ex"], neg["ex"], equal_var=False).statistic,
                    "ex_all_pct": g["ex"].mean()*100, "ex_all_t": g["ex"].mean()/g["ex"].std()*np.sqrt(len(g))})
    out["horizons_rising"] = pd.DataFrame(res)
    # 5-day grid, rising: sr quintiles and volume ratio terciles
    h = 5
    g = B[(B["idx"] % h == 0) & (B["regime_trend"] == "rising")].dropna(subset=["f5", "sr", "vr"]).copy()
    drift = B[B["idx"] % h == 0].groupby("coin")["f5"].mean()
    g["ex"] = g["f5"] - g["coin"].map(drift)
    g["srq"] = pd.qcut(g["sr"], 5, labels=False)
    out["sr_quintile_5d"] = g.groupby("srq").agg(n=("ex","size"), sr=("sr","mean"), ex_pct=("ex", lambda x: x.mean()*100),
        t=("ex", lambda x: x.mean()/x.std()*np.sqrt(len(x))))
    g["vq"] = pd.qcut(g["vr"], 3, labels=False)
    out["sr_pos_by_volume_5d"] = g[g["sr"] > 0].groupby("vq").agg(n=("ex","size"), vr=("vr","mean"),
        ex_pct=("ex", lambda x: x.mean()*100), t=("ex", lambda x: x.mean()/x.std()*np.sqrt(len(x))))
    out["by_agitation_5d"] = g.groupby(["regime_agitation", g["sr"] > 0]).agg(n=("ex","size"),
        ex_pct=("ex", lambda x: x.mean()*100), t=("ex", lambda x: x.mean()/x.std()*np.sqrt(len(x))))
    # trade concentration
    T = pd.concat([t.assign(coin=c) for c, ws in data["trades"].items() for w, t in ws.items() if len(t)], ignore_index=True)
    p = T["net_profit_loss_percent"].sort_values(ascending=False)
    out["trades"] = pd.Series({"n": len(T), "sum_net": p.sum(), "top10_sum": p.head(10).sum(), "top5pct_sum": p.head(max(1,len(p)//20)).sum(),
        "win_share": (p > 0).mean(), "median_dur_days": T["duration_minutes"].median()/1440})
    return out
