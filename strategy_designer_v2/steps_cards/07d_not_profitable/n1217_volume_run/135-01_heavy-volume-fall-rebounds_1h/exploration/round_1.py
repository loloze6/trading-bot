def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 48
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            # raw component and 24h return
            r24 = b["close"] / b["close"].shift(24) - 1
            for i in range(0, len(b) - H, H):
                rows.append(dict(coin=coin, win=w, ts=b["timestamp"].iloc[i],
                                 fwd=c[i + H] / c[i] - 1, fc=b["forecast"].iloc[i],
                                 r24=r24.iloc[i],
                                 tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                                 alloc=b["postRebalance_current_allocation"].iloc[i]))
    g = pd.DataFrame(rows)
    g["drift"] = g.groupby("coin")["fwd"].transform("mean")
    g["sd"] = g.groupby("coin")["fwd"].transform("std")
    g["ab"] = g["fwd"] - g["drift"]
    g["day"] = pd.to_datetime(g["ts"]).dt.floor("D")

    def summ(sub):
        if len(sub) < 5:
            return pd.Series(dict(n=len(sub)))
        d = sub.groupby("day")["ab"].sum()
        nd = len(d)
        t = sub["ab"].mean() / (d.std(ddof=1) * np.sqrt(nd) / len(sub)) if nd > 2 else np.nan
        return pd.Series(dict(n=len(sub), days=nd, total=sub["fwd"].mean(), unusual=sub["ab"].mean(),
                              strength=(sub["ab"] / sub["sd"]).mean(), t=t))

    pos = g[g.fc > 0].copy()
    pos["q"] = pd.qcut(pos["fc"].rank(method="first"), 5, labels=["q1", "q2", "q3", "q4", "q5"])
    out = {}
    out["by forecast quintile"] = pos.groupby("q").apply(summ)
    out["forecast zero vs pos"] = g.groupby(g.fc > 0).apply(summ)
    top = pos[pos.q.isin(["q4", "q5"])]
    out["fc>0 by regime"] = pos.groupby(["tr", "ag"]).apply(summ)
    out["fc==0 by regime"] = g[g.fc == 0].groupby(["tr", "ag"]).apply(summ)
    out["top2quint by regime"] = top.groupby(["tr", "ag"]).apply(summ)
    out["fc>0 by year"] = pos.groupby(pd.to_datetime(pos.ts).dt.year).apply(summ)
    # forecast quantiles and allocation level
    out["fc quantiles"] = pos["fc"].describe(percentiles=[.1, .25, .5, .75, .9, .95])
    out["alloc by quintile"] = pos.groupby("q")["alloc"].mean()
    # book daily
    dl = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            bb = data["bars"][coin][w].copy()
            bb["day"] = pd.to_datetime(bb["timestamp"]).dt.floor("D")
            last = bb.groupby("day").last()[["regime_trend", "regime_agitation", "postRebalance_current_allocation"]]
            d2 = d.copy()
            d2["day"] = pd.to_datetime(d2["day"]).dt.floor("D")
            d2 = d2.merge(last.shift(1).reset_index(), on="day", how="left")
            d2["coin"] = coin; d2["win"] = w
            dl.append(d2)
    D = pd.concat(dl).dropna(subset=["book_return", "coin_return"])
    D["timing"] = D["book_return"] - D["coin_return"]
    out["book vs hold by regime (prev close)"] = D.groupby(["regime_trend", "regime_agitation"]).agg(
        n=("book_return", "size"), book=("book_return", "mean"), hold=("coin_return", "mean"),
        book_sd=("book_return", "std"), hold_sd=("coin_return", "std"),
        alloc=("postRebalance_current_allocation", "mean"))
    # portfolio day returns
    P = D.groupby(["win", "day"]).agg(book=("book_return", "mean"), hold=("coin_return", "mean")).reset_index()
    P = P.sort_values(["win", "day"], key=lambda s: s.str[1:].astype(int) if s.name == "win" else s)
    v = (1 + P["book"]).cumprod(); dd = v / v.cummax() - 1
    P["dd"] = dd.values
    i = dd.values.argmin(); pk = v.values[:i + 1].argmax()
    fall = P.iloc[pk:i + 1]
    out["deepest fall"] = pd.Series(dict(depth=dd.min(), days=len(fall), win_start=fall.win.iloc[0],
                                         win_end=fall.win.iloc[-1], book_sum=fall.book.sum(), hold_sum=fall.hold.sum()))
    m = D.merge(fall[["win", "day"]], on=["win", "day"])
    out["deepest fall regime mix"] = m.groupby(["regime_trend", "regime_agitation"]).agg(
        n=("book_return", "size"), book=("book_return", "mean"), hold=("coin_return", "mean"),
        alloc=("postRebalance_current_allocation", "mean"))
    # trades
    T = pd.concat([t.assign(coin=c) for c, ws in data["trades"].items() for t in ws.values()])
    T["fq"] = pd.qcut(T["entry_forecast"].rank(method="first"), 5, labels=False)
    out["trades by entry fc quintile"] = T.groupby("fq").agg(n=("side", "size"), gross=("profit_loss_percent", "mean"),
                                                            net=("net_profit_loss_percent", "mean"),
                                                            hrs=("duration_minutes", lambda x: x.mean() / 60),
                                                            fc=("entry_forecast", "mean"))
    return out
