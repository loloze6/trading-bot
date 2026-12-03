def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    # trades: inversion of entry forecast, with Welch t, by coin and by year
    tr = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            if len(t): tr.append(t.assign(coin=coin, win=w))
    T = pd.concat(tr, ignore_index=True)
    T["yr"] = pd.to_datetime(T.entry_time).dt.year
    T["fq"] = pd.qcut(T.entry_forecast.rank(method="first"), 3, labels=False)
    lo = T[T.fq == 0].net_profit_loss_percent; hi = T[T.fq == 2].net_profit_loss_percent
    out["trades low minus high forecast tercile"] = pd.DataFrame({"diff": [lo.mean() - hi.mean()],
        "welch t": [stats.ttest_ind(lo, hi, equal_var=False).statistic],
        "spearman rho fc vs net": [stats.spearmanr(T.entry_forecast, T.net_profit_loss_percent)[0]],
        "spearman p": [stats.spearmanr(T.entry_forecast, T.net_profit_loss_percent)[1]]}).round(3)
    out["trades by coin x tercile"] = T.groupby(["coin", "fq"])["net_profit_loss_percent"].agg(["mean", "count"]).round(2)
    out["trades by year"] = T.groupby("yr")["net_profit_loss_percent"].agg(["mean", "count"]).round(2)
    out["entry forecast quantiles"] = T.entry_forecast.describe().round(2)
    # book daily returns: days in regime, by coin, by year
    rows = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            b = data["bars"][coin][w]
            reg = b.assign(day=pd.to_datetime(b.timestamp).dt.floor("D")).groupby("day")[["regime_trend", "regime_agitation", "postRebalance_current_allocation"]].last()
            dd = d.copy(); dd["day"] = pd.to_datetime(dd["day"]).dt.floor("D")
            dd = dd.merge(reg, left_on="day", right_index=True, how="left")
            dd["prevcc"] = ((dd.regime_trend == "choppy") & (dd.regime_agitation == "calm")).shift(1)
            dd["prevpos"] = dd.postRebalance_current_allocation.shift(1)
            dd["coin"] = coin
            rows.append(dd)
    D = pd.concat(rows, ignore_index=True)
    C = D[D.prevcc == True].dropna(subset=["book_return"])
    C["yr"] = pd.to_datetime(C.day).dt.year
    g = C.groupby("coin")["book_return"].agg(["mean", "std", "count"])
    g["t"] = g["mean"] / (g["std"] / np.sqrt(g["count"]))
    out["book cc days by coin"] = g.round(4)
    out["book cc days by year"] = C.groupby("yr")["book_return"].agg(["mean", "count"]).round(4)
    # position size vs next-day coin return
    C2 = C.dropna(subset=["prevpos", "coin_return"])
    C2 = C2.assign(pq=pd.qcut(C2.prevpos.rank(method="first"), 3, labels=False))
    out["coin return by held position tercile"] = C2.groupby("pq").agg(pos=("prevpos", "mean"), cr=("coin_return", "mean"), n=("coin_return", "count")).round(4)
    return out
