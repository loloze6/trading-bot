def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]; days = data["days"]
    # per coin daily frame with regime at day's last bar, position at day's close
    rows = []
    for c in bars:
        for w in bars[c]:
            b = bars[c][w].copy()
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            last = b.groupby("day").last()
            d = days[c][w].copy(); d["day"] = pd.to_datetime(d["day"]).dt.floor("D")
            d = d.set_index("day")
            d["reg"] = (last["regime_trend"] + " " + last["regime_agitation"]).reindex(d.index)
            d["pos"] = last["postRebalance_current_allocation"].reindex(d.index)
            d["prevreg"] = d["reg"].shift(1); d["prevpos"] = d["pos"].shift(1)
            cl = d["close"]
            r1 = cl.pct_change()
            sd = r1.rolling(20).std()
            d["z"] = (r1 / sd)
            for h in [1, 3, 5, 10, 20]:
                d[f"f{h}"] = cl.shift(-h) / cl - 1
            d["coin"] = c; d["win"] = w; d["year"] = d.index.year
            d["pos_i"] = np.arange(len(d))
            rows.append(d.reset_index())
    D = pd.concat(rows, ignore_index=True)
    cm = D.groupby("coin")["coin_return"].mean()
    D["cmean"] = D["coin"].map(cm)
    # book on regime days: day's return carried by prev close's regime
    R = D[D["prevreg"] == "rising calm"].dropna(subset=["book_return"])
    R = R.assign(drift=R["prevpos"] * R["cmean"])
    daily = R.groupby("day").agg(book=("book_return", "mean"), hold=("coin_return", "mean"), drift=("drift", "mean"))
    out["book_days"] = pd.Series({"n_days": len(daily), "book_mean_bps": daily.book.mean()*1e4,
        "hold_mean_bps": daily.hold.mean()*1e4, "drift_part_bps": daily.drift.mean()*1e4,
        "timing_bps": (daily.book - daily.drift).mean()*1e4,
        "t_timing": stats.ttest_1samp(daily.book - daily.drift, 0).statistic,
        "mean_pos": R["prevpos"].mean(),
        "coin_mean_all_bps": D["coin_return"].mean()*1e4,
        "rc_coin_mean_bps": R["coin_return"].mean()*1e4,
        "t_rc_vs_all": stats.ttest_ind(R["coin_return"], D.loc[D["prevreg"]!="rising calm","coin_return"].dropna(), equal_var=False).statistic})
    out["by_coin"] = R.groupby("coin").agg(n=("book_return", "size"), book_bps=("book_return", lambda x: x.mean()*1e4),
        hold_bps=("coin_return", lambda x: x.mean()*1e4), sum_book=("book_return", "sum"))
    out["by_year"] = R.groupby("year").agg(n=("book_return", "size"), book_bps=("book_return", lambda x: x.mean()*1e4),
        hold_bps=("coin_return", lambda x: x.mean()*1e4), sum_book=("book_return", "sum"))
    out["by_window"] = R.groupby("win").agg(n=("book_return", "size"), book_bps=("book_return", lambda x: x.mean()*1e4),
        hold_bps=("coin_return", lambda x: x.mean()*1e4), sum_book=("book_return", "sum"))
    # forward returns in rising calm by z bucket, per horizon, non-overlapping grid
    RC = D[D["reg"] == "rising calm"].dropna(subset=["z"])
    res = []
    for h in [1, 3, 5, 10, 20]:
        g = RC[(RC["pos_i"] % h == 0)].dropna(subset=[f"f{h}"])
        allm = D[(D["pos_i"] % h == 0)].groupby("coin")[f"f{h}"].mean()
        ex = g[f"f{h}"] - g["coin"].map(allm)
        sl = stats.linregress(g["z"], ex)
        up = g["z"] > 0
        res.append({"h": h, "n": len(g), "rc_excess_mean_pct": ex.mean()*100, "t_ex": stats.ttest_1samp(ex, 0).statistic,
                    "slope_z": sl.slope*100, "t_slope": sl.slope/sl.stderr,
                    "ex_up_pct": ex[up].mean()*100, "ex_down_pct": ex[~up].mean()*100,
                    "t_up_minus_down": stats.ttest_ind(ex[up], ex[~up], equal_var=False).statistic})
    out["rc_fwd_by_h"] = pd.DataFrame(res)
    g = RC[(RC["pos_i"] % 10 == 0)].dropna(subset=["f10"])
    g = g.assign(zb=pd.qcut(g["z"], 5, labels=False))
    out["rc_f10_by_zquint"] = g.groupby("zb").agg(n=("f10", "size"), z=("z", "mean"), f10_pct=("f10", lambda x: x.mean()*100))
    # forward 10d by days into rising calm period
    RC2 = D.copy()
    RC2["isrc"] = RC2["reg"] == "rising calm"
    RC2["run"] = RC2.groupby(["coin", "win"])["isrc"].transform(lambda s: s.groupby((s != s.shift()).cumsum()).cumcount() + 1)
    q = RC2[RC2["isrc"] & (RC2["pos_i"] % 10 == 0)].dropna(subset=["f10"])
    q = q.assign(age=pd.cut(q["run"], [0, 10, 30, 60, 1000]))
    out["rc_f10_by_age"] = q.groupby("age").agg(n=("f10", "size"), f10_pct=("f10", lambda x: x.mean()*100), sd=("f10", "std"))
    # 20-day prior return in rising calm vs f10
    D["r20"] = D.groupby(["coin", "win"])["close"].transform(lambda s: s / s.shift(20) - 1)
    q2 = D[(D["reg"] == "rising calm") & (D["pos_i"] % 10 == 0)].dropna(subset=["f10", "r20"])
    q2 = q2.assign(rb=pd.qcut(q2["r20"], 4, labels=False))
    out["rc_f10_by_r20q"] = q2.groupby("rb").agg(n=("f10", "size"), r20=("r20", "mean"), f10_pct=("f10", lambda x: x.mean()*100))
    sl = stats.linregress(q2["r20"], q2["f10"]); out["r20_slope_t"] = float(sl.slope/sl.stderr)
    return out
