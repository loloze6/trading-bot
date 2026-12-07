def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    bars = data["bars"]; days = data["days"]; trades = data["trades"]
    rows = []
    for coin in bars:
        for w, b in bars[coin].items():
            b = b.copy()
            b["ts"] = pd.to_datetime(b["timestamp"])
            b["day"] = b["ts"].dt.floor("D")
            b["year"] = b["ts"].dt.year
            b["inreg"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            b["pos"] = b["postRebalance_current_allocation"]
            b["nret"] = b["close"].shift(-1) / b["close"] - 1
            b["gain"] = b["pos"] * b["nret"]
            # stretch age: consecutive in-regime days
            g = (b["inreg"] != b["inreg"].shift()).cumsum()
            b["age"] = b.groupby(g).cumcount() + 1
            b.loc[~b["inreg"], "age"] = np.nan
            b["f10"] = b["close"].shift(-10) / b["close"] - 1
            b["f5"] = b["close"].shift(-5) / b["close"] - 1
            b["f20"] = b["close"].shift(-20) / b["close"] - 1
            b["dd200"] = b["close"] / b["close"].rolling(60, min_periods=20).max() - 1
            b["r20"] = b["close"] / b["close"].shift(20) - 1
            b["pos_i"] = np.arange(len(b))
            b["coin"] = coin; b["w"] = w
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    # coin mean daily return over all windows
    cm = B.groupby("coin")["nret"].mean()
    B["drift_gain"] = B["pos"] * B["coin"].map(cm)
    R = B[B["inreg"]].dropna(subset=["nret"])
    # book on regime days: mean over coins per day
    daybook = R.groupby("day").agg(book=("gain", "mean"), hold=("nret", "mean"), drift=("drift_gain", "mean"), year=("year", "first"))
    out["book_regime_days"] = pd.Series({
        "days": len(daybook), "mean_bps": daybook.book.mean()*1e4,
        "sharpe": daybook.book.mean()/daybook.book.std()*np.sqrt(365),
        "hold_mean_bps": daybook.hold.mean()*1e4,
        "hold_sharpe": daybook.hold.mean()/daybook.hold.std()*np.sqrt(365),
        "drift_part_bps": daybook.drift.mean()*1e4,
        "timing_bps": (daybook.book.mean()-daybook.drift.mean())*1e4,
        "mean_pos": R["pos"].mean()})
    out["by_coin"] = R.groupby("coin").agg(coindays=("gain", "size"), gain_bps=("gain", lambda x: x.mean()*1e4),
        sum_gain=("gain", "sum"), hold_bps=("nret", lambda x: x.mean()*1e4), pos=("pos", "mean"))
    out["by_year"] = R.groupby("year").agg(coindays=("gain", "size"), sum_gain=("gain", "sum"),
        hold_bps=("nret", lambda x: x.mean()*1e4), pos=("pos", "mean"))
    out["by_window"] = R.groupby("w").agg(coindays=("gain", "size"), sum_gain=("gain", "sum"),
        hold_bps=("nret", lambda x: x.mean()*1e4))
    # age buckets with 10-day grid
    G = R[(R["pos_i"] % 10 == 0)].dropna(subset=["f10"])
    d10 = B[B["pos_i"] % 10 == 0].groupby("coin")["f10"].mean()
    G = G.assign(ex10=G["f10"] - G["coin"].map(d10))
    G["agebin"] = pd.cut(G["age"], [0, 20, 40, 60, 90, 150, 1000])
    out["age_bins_10d_grid"] = G.groupby("agebin", observed=True).agg(n=("ex10", "size"),
        ex10_mean=("ex10", "mean"), f10_mean=("f10", "mean"), pos=("pos", "mean"))
    # daily gain by age bin (all regime days)
    R2 = R.assign(agebin=pd.cut(R["age"], [0, 20, 40, 60, 90, 150, 1000]))
    out["age_bins_daily"] = R2.groupby("agebin", observed=True).agg(n=("gain", "size"),
        sum_gain=("gain", "sum"), nret_bps=("nret", lambda x: x.mean()*1e4), pos=("pos", "mean"))
    # depth (dd from 60d high) and 20d return bins
    G["ddq"] = pd.qcut(G["dd200"], 4, duplicates="drop")
    out["dd60_quartiles_10d"] = G.groupby("ddq", observed=True).agg(n=("ex10", "size"), ex10=("ex10", "mean"),
        t=("ex10", lambda x: x.mean()/x.std()*np.sqrt(len(x))))
    G["r20q"] = pd.qcut(G["r20"], 4, duplicates="drop")
    out["r20_quartiles_10d"] = G.groupby("r20q", observed=True).agg(n=("ex10", "size"), ex10=("ex10", "mean"),
        t=("ex10", lambda x: x.mean()/x.std()*np.sqrt(len(x))))
    # concentration: top days
    s = daybook.book.sort_values(ascending=False)
    out["concentration"] = pd.Series({"total": s.sum(), "top5": s.head(5).sum(), "top10": s.head(10).sum(),
        "bottom10": s.tail(10).sum(), "corr_book_hold": daybook.book.corr(daybook.hold)})
    # trades
    T = pd.concat([t.assign(coin=c) for c in trades for t in trades[c].values()], ignore_index=True)
    if len(T):
        out["trades"] = T.groupby("coin").agg(n=("net_profit_loss_percent", "size"),
            mean_net=("net_profit_loss_percent", "mean"), sum_net=("net_profit_loss_percent", "sum"),
            max_net=("net_profit_loss_percent", "max"))
    return out
